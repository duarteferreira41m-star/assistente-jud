from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Legal AI Studio"
    api_prefix: str = "/api"
    database_url: str = "sqlite:///./legal_ai_studio.db"


settings = Settings()
