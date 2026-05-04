from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL:         str
    REDIS_URL:            str = "redis://localhost:6379"
    SECRET_KEY:           str
    TOKEN_EXPIRE_MINUTES: int = 1440

    SMTP_HOST:     str = "smtp.gmail.com"
    SMTP_PORT:     int = 465
    SMTP_USER:     str = ""
    SMTP_PASSWORD: str = ""
    EMAIL_FROM:    str = ""

    class Config:
        env_file = ".env"

settings = Settings()