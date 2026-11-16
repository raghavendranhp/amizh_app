from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from uuid import uuid4

import jwt
import pytest
from cryptography.hazmat.primitives.asymmetric import ec
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app import auth
from app.audit import AuditEntry
from app.config import settings
from app.db import Base, database
from app.errors import ApiError
from app.main import create_app
from app.roles import Role
from app.users import User


@pytest.fixture
def app_db(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
    settings.cache_clear()
    db = create_engine("sqlite://", poolclass=StaticPool,
                       connect_args={"check_same_thread": False})
    Base.metadata.create_all(db)
    with Session(db) as session:
        users = [
            User(id=uuid4(), auth_subject=uuid4(), role=role, display_name=name)
            for role, name in [(Role.SUPER_ADMIN, "Admin"), (Role.TEACHER, "Teacher"),
                               (Role.STUDENT, "மீனா")]
        ]
        session.add_all(users)
        session.commit()
        subjects = {str(user.role): user.auth_subject for user in users}
        ids = {str(user.role): str(user.id) for user in users}

    def dependency():
        with Session(db) as session:
            yield session

    def verify(token):
        if token not in subjects:
            raise ApiError(401, "INVALID_SESSION", "Sign in again.")
        return subjects[token]

    monkeypatch.setattr(auth, "verify_token", verify)
    app = create_app()
    app.dependency_overrides[database] = dependency
    yield TestClient(app), db, ids, subjects
    db.dispose()
    settings.cache_clear()


def bearer(role):
    return {"Authorization": f"Bearer {role}"}


def test_protection_and_profile(app_db):
    client, _, _, _ = app_db
    assert client.get("/health").status_code == 200
    assert client.get("/ready").status_code == 200
    assert client.get("/api/v1/auth/me").status_code == 401
    assert client.get("/api/v1/auth/me", headers=bearer("invalid")).status_code == 401
    student = bearer("STUDENT")
    response = client.get("/api/v1/auth/me", headers=student)
    assert response.json()["role"] == "STUDENT"
    assert "auth_subject" not in response.json()
    assert client.get("/api/v1/users", headers=student).status_code == 403
    teacher = bearer("TEACHER")
    assert client.post("/api/v1/users/teachers", headers=teacher, json={
        "email": "staff@example.com", "display_name": "New teacher",
    }).status_code == 403
    assert client.patch("/api/v1/users/me", headers=student, json={
        "display_name": "Student", "role": "SUPER_ADMIN",
    }).status_code == 422
    updated = client.patch("/api/v1/users/me", headers=student, json={"display_name": "தமிழ்"})
    assert updated.json()["display_name"] == "தமிழ்"
    assert client.get("/api/v1/users/me", headers=teacher).json()["display_name"] == "Teacher"


def test_account_status_audit_and_last_admin(app_db):
    client, db, ids, _ = app_db
    admin = bearer("SUPER_ADMIN")
    assert client.patch("/api/v1/users/"+ids["SUPER_ADMIN"]+"/status",
                        headers=admin,json={"active":False}).status_code == 409
    teacher_path = "/api/v1/users/"+ids["TEACHER"]+"/status"
    assert client.patch(teacher_path,headers=bearer("STUDENT"),
                        json={"active":False}).status_code == 403
    for active in [False, False, True]:
        response = client.patch(teacher_path,headers=admin,json={"active":active})
        assert response.status_code == 200
        assert client.get("/api/v1/auth/me", headers=bearer("TEACHER")).status_code == (
            200 if active else 403
        )
    with Session(db) as session:
        entries = list(session.scalars(select(AuditEntry)))
        assert len(entries) == 2
        assert {entry.details["active"] for entry in entries} == {True, False}
        assert all(entry.actor_id and entry.request_id for entry in entries)


def test_provision_and_idempotent_signup(app_db, monkeypatch):
    client, db, _, subjects = app_db
    external_teacher, external_student, unknown = uuid4(), uuid4(), uuid4()
    monkeypatch.setattr(auth, "invite_teacher", lambda _: external_teacher)
    monkeypatch.setattr(auth, "verified_signup", lambda subject, _: subject == external_student)
    subjects.update({"public":external_student, "unmapped":unknown})
    admin = bearer("SUPER_ADMIN")
    assert client.get("/api/v1/auth/me",headers=bearer("unmapped")).status_code == 403
    responses = [client.post("/api/v1/users/teachers", headers=admin, json={
        "email":"staff@example.com","display_name":"New teacher"}) for _ in range(2)]
    assert all(response.status_code == 200 for response in responses)
    assert responses[0].json() == responses[1].json()
    assert responses[0].json()["role"] == "TEACHER"
    mapped = [client.get("/api/v1/auth/me", headers=bearer("public")).json() for _ in range(2)]
    assert mapped[0] == mapped[1]
    assert mapped[0]["role"] == "STUDENT"
    with Session(db) as session:
        assert len(list(session.scalars(select(AuditEntry)))) == 1


def test_token_signature_expiry_issuer_and_audience(monkeypatch):
    monkeypatch.setenv("DATABASE_URL","sqlite://")
    settings.cache_clear()
    issuer = "https://provider.example/auth/v1"
    monkeypatch.setattr(auth,"provider_base",lambda:issuer)
    private_key = ec.generate_private_key(ec.SECP256R1())
    signing_key = SimpleNamespace(key=private_key.public_key(), algorithm_name="ES256")
    monkeypatch.setattr(auth,"key_set",lambda _:SimpleNamespace(
        get_signing_key_from_jwt=lambda _:signing_key
    ))
    subject = uuid4()
    future = datetime.now(timezone.utc)+timedelta(minutes=5)
    payload = {"sub":str(subject),"iss":issuer,"aud":"authenticated","exp":future}

    def encode(claims, key=private_key):
        return jwt.encode(claims,key,algorithm="ES256",headers={"kid":"test"})

    assert auth.verify_token(encode(payload)) == subject
    for token in [
        encode({**payload,"aud":"wrong"}),
        encode({**payload,"iss":"https://other.example"}),
        encode({**payload,"exp":future-timedelta(minutes=10)}),
        encode(payload, ec.generate_private_key(ec.SECP256R1())),
    ]:
        with pytest.raises(ApiError) as error:
            auth.verify_token(token)
        assert error.value.status == 401
    settings.cache_clear()


def test_invalid_requests_return_safe_errors(app_db):
    client, _, _, _ = app_db
    private_input = "example-private-value"
    validation = client.patch("/api/v1/users/me", headers=bearer("STUDENT"), json={
        "display_name": "Student", "role": private_input,
    })
    assert validation.status_code == 422
    assert private_input not in validation.text
    for response, code in [
        (validation, "VALIDATION_ERROR"),
        (client.get("/api/v1/auth/me"), "SIGN_IN_REQUIRED"),
    ]:
        error = response.json()["error"]
        assert error["code"] == code
        assert error["request_id"] == response.headers["x-request-id"]
        assert response.headers["cache-control"] == "no-store"
