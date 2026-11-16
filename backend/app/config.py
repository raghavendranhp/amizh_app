from functools import lru_cache

from pydantic import AnyHttpUrl, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: SecretStr
    supabase_url: AnyHttpUrl | None = None
    supabase_publishable_key: SecretStr | None = None
    supabase_service_role_key: SecretStr | None = None
    app_origin: AnyHttpUrl | None = None
    auth_audience: str = "authenticated"
    app_env: str = "development"
    model_config = SettingsConfigDict(extra="ignore", env_ignore_empty=True)


@lru_cache
def settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
