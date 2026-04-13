import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "Handyman Leads App")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./handyman.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key")

    TELEGRAM_BOT_TOKEN: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID: str = os.getenv("TELEGRAM_CHAT_ID", "")
    NEXTDOOR_BEARER_TOKEN: str = os.getenv("NEXTDOOR_BEARER_TOKEN", "")

    LEAD_SOURCE: str = os.getenv("LEAD_SOURCE", "mock")


settings = Settings()