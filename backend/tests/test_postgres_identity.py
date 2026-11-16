import os
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import pytest
from sqlalchemy import delete, select
from sqlalchemy.engine import make_url
from sqlalchemy.orm import Session

from app.audit import AuditEntry
from app.db import engine
from app.errors import ApiError
from app.roles import Role
from app.services import set_status
from app.users import User


@pytest.mark.skipif(os.getenv("AMIZH_TEST_POSTGRES") != "1", reason="Requires the CI PostgreSQL database")
def test_concurrent_admin_deactivation_preserves_one_active():
    assert make_url(os.environ["DATABASE_URL"]).database == "amizh_ci"
    db = engine()
    ids = [uuid4(), uuid4()]
    with Session(db) as session:
        assert session.scalar(select(User.id).where(User.role == Role.SUPER_ADMIN)) is None
        session.add_all(User(id=id_, auth_subject=uuid4(), role=Role.SUPER_ADMIN,
                             display_name="Concurrency test") for id_ in ids)
        session.commit()

    def attempt(id_):
        with Session(db) as session:
            actor = session.get(User, id_)
            assert actor is not None
            try:
                set_status(session, actor, id_, False, uuid4())
                return 200
            except ApiError as error:
                return error.status

    try:
        with ThreadPoolExecutor(max_workers=2) as pool:
            assert sorted(pool.map(attempt, ids)) == [200, 409]
        with Session(db) as session:
            active = list(session.scalars(select(User.id).where(User.id.in_(ids), User.active)))
            assert len(active) == 1
    finally:
        with Session(db) as session:
            session.execute(delete(AuditEntry).where(AuditEntry.actor_id.in_(ids)))
            session.execute(delete(User).where(User.id.in_(ids)))
            session.commit()
