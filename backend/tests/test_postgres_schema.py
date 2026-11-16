import os
from uuid import uuid4

import pytest
from sqlalchemy import inspect, insert, select
from sqlalchemy.engine import make_url
from sqlalchemy.exc import IntegrityError

from app.db import engine
from app.users import User


@pytest.mark.skipif(os.getenv("AMIZH_TEST_POSTGRES") != "1", reason="Requires PostgreSQL")
def test_migrated_identity_schema():
    url = make_url(os.environ["DATABASE_URL"])
    assert url.get_backend_name() == "postgresql"
    assert url.database == "amizh_ci"
    db = engine()
    schema = inspect(db)
    assert {"users", "audit_log"} <= set(schema.get_table_names())
    indexes = {
        table: {index["name"]: index["column_names"] for index in schema.get_indexes(table)}
        for table in ("users", "audit_log")
    }
    assert indexes["users"]["ix_users_role_active"] == ["role", "active"]
    assert indexes["audit_log"]["ix_audit_actor_time"] == ["actor_id", "created_at"]
    assert indexes["audit_log"]["ix_audit_target_time"] == ["entity_type", "entity_id", "created_at"]
    assert any(
        key["constrained_columns"] == ["actor_id"] and key["referred_table"] == "users"
        for key in schema.get_foreign_keys("audit_log")
    )

    with db.connect() as connection:
        user_id, subject = uuid4(), uuid4()
        users = User.__table__
        connection.execute(insert(users).values(
            id=user_id, auth_subject=subject, role="STUDENT", display_name="மீனா",
        ))
        assert connection.scalar(select(User.active).where(User.id == user_id)) is True
        assert connection.scalar(select(User.display_name).where(User.id == user_id)) == "மீனா"

        for invalid_subject, role in ((subject, "STUDENT"), (uuid4(), "INVALID")):
            with pytest.raises(IntegrityError), connection.begin_nested():
                connection.execute(insert(users).values(
                    id=uuid4(), auth_subject=invalid_subject, role=role, display_name="Test",
                ))
        connection.rollback()
