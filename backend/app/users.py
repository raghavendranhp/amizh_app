from datetime import datetime
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, EmailStr, StringConstraints, StrictBool
from sqlalchemy import Boolean, CheckConstraint, DateTime, Index, String, Uuid, func, true
from sqlalchemy.orm import Mapped, mapped_column
from typing import Annotated

from .db import Base
from .roles import Role


class User(Base):
    __tablename__ = "users"
    __table_args__ = (
        CheckConstraint("role IN ('SUPER_ADMIN','TEACHER','STUDENT')", name="ck_users_role"),
        CheckConstraint("length(trim(display_name)) > 0", name="ck_users_display_name"),
        Index("ix_users_role_active", "role", "active"),
    )
    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    auth_subject: Mapped[UUID] = mapped_column(Uuid, unique=True)
    role: Mapped[str] = mapped_column(String(16))
    display_name: Mapped[str] = mapped_column(String(100))
    active: Mapped[bool] = mapped_column(Boolean, server_default=true())
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )


class UserView(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    display_name: str
    role: Role
    active: bool


class UsersPage(BaseModel):
    items: list[UserView]
    next_cursor: UUID | None


class ProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    display_name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class TeacherInvite(ProfileUpdate):
    email: EmailStr


class StatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    active: StrictBool
