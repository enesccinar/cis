import os

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "CIS API"
    app_env: str = "local"
    app_host: str = "0.0.0.0"
    app_port: int = 8080

    class Config:
        env_file = ".env"


def get_settings() -> Settings:
    return Settings(
        app_name=os.getenv("APP_NAME", "CIS API"),
        app_env=os.getenv("APP_ENV", "local"),
        app_host=os.getenv("APP_HOST", "0.0.0.0"),
        app_port=int(os.getenv("APP_PORT", 8080)),
    )
