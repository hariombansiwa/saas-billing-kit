from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "saas-billing-kit"
    database_url: str = "sqlite+aiosqlite:///./data/saas.db"
    jwt_secret: str = "change-me-jwt"
    stripe_secret_key: str = ""
    stripe_webhook_secret: str = ""
    stripe_price_pro: str = "price_pro_xxx"

    admin_api_key: str = "dev-admin-key"


@lru_cache
def get_settings() -> Settings:
    return Settings()
