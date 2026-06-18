from typing import Optional
from pydantic import RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "FactoryMind AI"
    API_V1_STR: str = "/api/v1"
    ENVIRONMENT: str = "development"

    # Database Parameters
    POSTGRES_SERVER: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    DATABASE_URI: Optional[str] = None

    # Caching & Event Broker
    REDIS_URL: RedisDsn

    model_config = SettingsConfigDict(
       env_file="../.env", env_ignore_empty=True, extra="ignore"
    )

    def get_async_postgres_uri(self) -> str:
        if self.DATABASE_URI:
            return self.DATABASE_URI
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}/{self.POSTGRES_DB}"

settings = Settings()
