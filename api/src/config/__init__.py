from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore",
    )
    enable_docs: bool = True
    enable_logging: bool = False
    port: int = 8000
    ollama_url: str
    ollama_model: str
    embedding_model: str = ""
    database_url: str

    @property
    def database_url(self) -> str: 
        return "sqlite:///:memory:"



@lru_cache 
def get_settings() -> Settings:
    return Settings()


