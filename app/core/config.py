from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "ecotrack"
    DATABASE_URL: str = "sqlite+aiosqlite:///./ecotrack.db"
    SECRET_KEY: str = "change_me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"
    ADMIN_EMAIL: str = "admin@example.com"

    model_config = {
        "env_file": ".env"
    }

settings = Settings()
