from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import JSON, DateTime, ForeignKey, Index, String, Uuid, func
from sqlalchemy.orm import Mapped, Session, mapped_column

from .db import Base


class AuditEntry(Base):
    __tablename__ = "audit_log"
    __table_args__ = (
        Index("ix_audit_actor_time", "actor_id", "created_at"),
        Index("ix_audit_target_time", "entity_type", "entity_id", "created_at"),
    )
    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    actor_id: Mapped[UUID | None] = mapped_column(Uuid, ForeignKey("users.id", ondelete="RESTRICT"))
    action: Mapped[str] = mapped_column(String(48))
    entity_type: Mapped[str] = mapped_column(String(32))
    entity_id: Mapped[UUID] = mapped_column(Uuid)
    request_id: Mapped[UUID] = mapped_column(Uuid)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    details: Mapped[dict[str, bool | str]] = mapped_column("metadata", JSON)


def record(
    session: Session, action: str, actor: UUID | None, user_id: UUID,
    request_id: UUID, details: dict[str, bool | str],
) -> None:
    allowed = {
        "TEACHER_PROVISIONED": {"role"},
        "ACCOUNT_STATUS_CHANGED": {"active"},
        "SUPER_ADMIN_BOOTSTRAPPED": {"role"},
    }
    if set(details) != allowed[action]:
        raise ValueError("Unexpected audit fields")
    session.add(AuditEntry(
        actor_id=actor, action=action, entity_type="user",
        entity_id=user_id, request_id=request_id, details=details,
    ))
