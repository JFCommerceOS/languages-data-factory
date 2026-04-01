from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    log_level: str = "INFO"

    api_host: str = "0.0.0.0"
    api_port: int = 8000

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "khmer_speech"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"

    redis_url: str = "redis://localhost:6379/0"
    storage_root: str = "./storage"

    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"

    target_sample_rate: int = 16000
    target_channels: int = 1

    segment_min_sec: float = 2.5
    segment_max_sec: float = 12.0
    segment_pad_ms: int = 200
    segment_merge_gap_ms: int = 300

    qa_approve_threshold: float = 0.80
    qa_review_threshold: float = 0.60
    min_khmer_ratio: float = 0.60

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
