from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr, EmailStr

class Settings(BaseSettings):
    model_config = SettingConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
        extra="ignore"
    )

    bot_token: SecretStr
    webhook_secret: SecretStr
    webhook_url: str
    debug: bool = False
    port: int = 8000

settings = Settings()
