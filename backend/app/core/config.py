from pathlib import Path
import os
from pydantic_settings import BaseSettings

# Load the .env file manually to ensure it's loaded
env_path = Path(__file__).parent.parent.parent / '.env'
if env_path.exists():
    from dotenv import load_dotenv
    load_dotenv(env_path)

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./todo_app.db"  # Default to SQLite if not set
    BETTER_AUTH_SECRET: str = "supersecret"

    class Config:
        case_sensitive = True

settings = Settings()