import os
from dotenv import load_dotenv
from sqlmodel import create_engine, SQLModel, Session

# Load environment variables from .env file
load_dotenv()

DATABASE_URL = os.environ.get("DATABASE_URL")

# Agar DATABASE_URL nahi mil raha toh error de, taake local file na banay
if not DATABASE_URL or "sqlite" in DATABASE_URL:
    raise ValueError("DATABASE_URL not found or is pointing to a sqlite database in .env file!")

# Neon (PostgreSQL) ke liye engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    from app.models import User, Task
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session