from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = (
        "postgresql://switchfinder:switchfinder@localhost:5432/switchfinder?sslmode=disable"
    )
    fetch_delay_seconds: float = 1.0
    user_agent: str = "switchfinder/0.1 (+https://github.com/sanujs/canadian-kbd-price-comparison)"


@lru_cache
def get_settings() -> Settings:
    return Settings()
