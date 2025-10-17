
import os
from pydantic import BaseModel

class Settings(BaseModel):
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    database_url: str = os.getenv("DATABASE_URL", "")
    allowed_origins: list[str] = os.getenv("ALLOWED_ORIGINS", "*").split(",")
    rate_limit: str = os.getenv("RATE_LIMIT", "60/minute")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
