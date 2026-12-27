from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encode="utf-8",
        extra="ignore"
    )
    bot_token: str 
    api_url: str = "http://localhost:8000"




@lru_cache 
def get_settings() -> None:
    return Settings()



