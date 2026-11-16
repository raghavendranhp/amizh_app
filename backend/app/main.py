from typing import Annotated
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException

from . import auth, services
from .config import settings
from .db import database
from .errors import ApiError
from .users import ProfileUpdate, StatusUpdate, TeacherInvite, User, UsersPage, UserView


def create_app() -> FastAPI:
    production = settings().app_env == "production"
    app = FastAPI(
        title="AMIZH Academy API",
        docs_url=None if production else "/docs",
        redoc_url=None if production else "/redoc",
        openapi_url=None if production else "/openapi.json",
    )

    @app.middleware("http")
    async def request_context(request: Request, call_next):
        request.state.request_id = uuid4()
        response = await call_next(request)
        response.headers["X-Request-ID"] = str(request.state.request_id)
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.exception_handler(ApiError)
    async def handled(request: Request, exc: ApiError) -> JSONResponse:
        return error_response(request, exc.status, exc.code, exc.message)

    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, exc: RequestValidationError) -> JSONResponse:
        return error_response(request, 422, "VALIDATION_ERROR", "Check the submitted fields.")

    @app.exception_handler(HTTPException)
    async def transport_error(request: Request, exc: HTTPException) -> JSONResponse:
        return error_response(request, exc.status_code, "HTTP_ERROR", "Request could not be completed.")

    @app.exception_handler(SQLAlchemyError)
    async def storage_error(request: Request, exc: SQLAlchemyError) -> JSONResponse:
        return error_response(request, 503, "STORAGE_UNAVAILABLE", "Please try again shortly.")

    @app.exception_handler(Exception)
    async def unexpected(request: Request, exc: Exception) -> JSONResponse:
        return error_response(request, 500, "INTERNAL_ERROR", "The request could not be completed.")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/ready")
    def ready(session: Db) -> dict[str, str]:
        session.execute(text("SELECT 1 FROM users LIMIT 1"))
        return {"status": "ready"}

    app.include_router(router)
    return app


def error_response(request: Request, status: int, code: str, message: str) -> JSONResponse:
    request_id = str(request.state.request_id)
    headers = {"X-Request-ID": request_id, "Cache-Control": "no-store"}
    if status == 401:
        headers["WWW-Authenticate"] = "Bearer"
    return JSONResponse(status_code=status, content={
        "error": {"code": code, "message": message, "request_id": request_id},
    }, headers=headers)


Db = Annotated[Session, Depends(database)]
Credential = Annotated[HTTPAuthorizationCredentials | None, Depends(HTTPBearer(auto_error=False))]


def current_user(session: Db, credential: Credential) -> User:
    if credential is None:
        raise ApiError(401, "SIGN_IN_REQUIRED", "Sign in to continue.")
    subject = auth.verify_token(credential.credentials)
    return services.identity(session, subject, credential.credentials)


Current = Annotated[User, Depends(current_user)]


def current_admin(user: Current) -> User:
    services.require_admin(user)
    return user


Admin = Annotated[User, Depends(current_admin)]
router = APIRouter(prefix="/api/v1")


@router.get("/auth/me", response_model=UserView)
@router.get("/users/me", response_model=UserView)
def get_profile(user: Current) -> User:
    return user


@router.patch("/users/me", response_model=UserView)
def update_profile(body: ProfileUpdate, user: Current, session: Db) -> User:
    # Recheck authorization after locking to serialize against deactivation.
    locked = session.get(User, user.id, with_for_update=True, populate_existing=True)
    if locked is None or not locked.active:
        raise ApiError(403, "ACCOUNT_UNAVAILABLE", "This account does not have access.")
    locked.display_name = body.display_name
    session.commit()
    return locked


@router.get("/users", response_model=UsersPage)
def list_users(user: Admin, session: Db, cursor: UUID | None = None,
               limit: Annotated[int, Query(ge=1, le=100)] = 25) -> UsersPage:
    query = select(User).order_by(User.id).limit(limit + 1)
    if cursor is not None:
        query = query.where(User.id > cursor)
    rows = list(session.scalars(query))
    return UsersPage(items=[UserView.model_validate(row) for row in rows[:limit]],
                     next_cursor=rows[limit-1].id if len(rows) > limit else None)


@router.post("/users/teachers", response_model=UserView)
def add_teacher(body: TeacherInvite, request: Request, user: Admin, session: Db) -> User:
    return services.provision_teacher(session, user, body.email,
                                      body.display_name, request.state.request_id)


@router.patch("/users/{user_id}/status", response_model=UserView)
def update_status(user_id: UUID, body: StatusUpdate, request: Request,
                  user: Admin, session: Db) -> User:
    return services.set_status(session, user, user_id, body.active, request.state.request_id)
