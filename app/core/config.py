from pydantic import BaseSettings, Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "OriGen Backend"
    API_V1_STR: str = "/api/v1"
    SQLALCHEMY_DATABASE_URI: str = Field(default="sqlite+aiosqlite:///./app.db")
    PAGE_SIZE_DEFAULT: int = 20
    PAGE_SIZE_MAX: int = 100

    class Config:
        env_file = ".env"

settings = Settings()
