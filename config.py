from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    bot_token: str = ""
    database_url: str = "postgresql+asyncpg://admin_hub:password@localhost:5432/admin_hub"
    owner_telegram_id: int | None = None

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
