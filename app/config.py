# app/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
    APP_NAME: str = "UpdaterAPI"
    API_TOKEN: str
    STATIC_DIR: str = "app/static"

settings = Settings()
