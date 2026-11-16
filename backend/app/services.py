from uuid import UUID

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from . import audit, auth
from .errors import ApiError
from .roles import Role
from .users import User


def find_subject(session: Session, subject: UUID) -> User | None:
    return session.scalar(select(User).where(User.auth_subject == subject))


def identity(session: Session, subject: UUID, token: str) -> User:
    user = find_subject(session, subject)
    if user is None and auth.verified_signup(subject, token):
        candidate = User(auth_subject=subject, role=Role.STUDENT, display_name="Student")
        try:
            with session.begin_nested():
                session.add(candidate)
                session.flush()
            session.commit()
            user = candidate
        except IntegrityError:
            user = find_subject(session, subject)
    if user is None or not user.active:
        raise ApiError(403, "ACCOUNT_UNAVAILABLE", "This account does not have access.")
    return user


def require_admin(user: User) -> None:
    if user.role != Role.SUPER_ADMIN or not user.active:
        raise ApiError(403, "FORBIDDEN", "You do not have access to this action.")


def locked_admins(session: Session) -> list[User]:
    return list(session.scalars(select(User).where(User.role == Role.SUPER_ADMIN)
                               .order_by(User.id).with_for_update()
                               .execution_options(populate_existing=True)))


def set_status(session: Session, actor: User, target_id: UUID,
               active: bool, request_id: UUID) -> User:
    # A consistent lock order serializes final-admin checks with other status writes.
    admins = locked_admins(session)
    require_admin(actor)
    target = session.get(User, target_id, with_for_update=True, populate_existing=True)
    if target is None:
        raise ApiError(404, "NOT_FOUND", "Account not found.")
    if target.active == active:
        return target
    if not active and target.role == Role.SUPER_ADMIN and sum(u.active for u in admins) <= 1:
        raise ApiError(409, "LAST_ADMIN", "The last active Super Admin cannot be deactivated.")
    target.active = active
    audit.record(session, "ACCOUNT_STATUS_CHANGED", actor.id, target.id, request_id,
                 {"active": active})
    session.commit()
    return target


def provision_teacher(session: Session, actor: User, email: str,
                      display_name: str, request_id: UUID) -> User:
    require_admin(actor)
    subject = auth.invite_teacher(email)
    locked_admins(session)
    require_admin(actor)
    existing = find_subject(session, subject)
    if existing is not None:
        if existing.role == Role.TEACHER:
            return existing
        raise ApiError(409, "ACCOUNT_EXISTS", "An account already uses that email.")
    user = User(auth_subject=subject, display_name=display_name, role=Role.TEACHER)
    session.add(user)
    session.flush()
    audit.record(session, "TEACHER_PROVISIONED", actor.id, user.id, request_id,
                 {"role": Role.TEACHER})
    session.commit()
    return user
