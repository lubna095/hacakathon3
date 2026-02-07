from sqlmodel import Field, SQLModel, Relationship
from typing import Optional, List
import uuid
from datetime import datetime, timedelta

class TaskBase(SQLModel):
    title: str

class Task(TaskBase, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    status: bool = Field(default=False)
    user_id: uuid.UUID = Field(foreign_key="user.id")

    user: Optional["User"] = Relationship(back_populates="tasks")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    status: Optional[bool] = None

class Session(SQLModel, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    session_token: str = Field(unique=True, index=True)
    user_id: uuid.UUID = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: datetime = Field(default_factory=lambda: datetime.utcnow() + timedelta(days=7))

    user: Optional["User"] = Relationship(back_populates="sessions")

class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: Optional[str] = None
    is_verified: bool = Field(default=False)

class User(UserBase, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str

    tasks: List["Task"] = Relationship(back_populates="user")
    sessions: List["Session"] = Relationship(back_populates="user")
    account: Optional["Account"] = Relationship(back_populates="user") # New relationship

class AccountBase(SQLModel):
    balance: float = Field(default=0.0)

class Account(AccountBase, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", unique=True) # One-to-one relationship

    user: Optional["User"] = Relationship(back_populates="account") # New relationship

class UserCreate(UserBase):
    password: str

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"
