from pydantic_settings import BaseSettings ,SettingsConfigDict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
class Settings(BaseSettings):
    APP_NAME:str
    APP_ENV:str ="development"
    DEBUG:bool = False
    DATABASE_URL:str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"

    REDIS_URL: str = "redis://localhost:6379/0"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    model_config=SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()