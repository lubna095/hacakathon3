from fastapi import APIRouter, Depends, HTTPException, status, Form
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select
from app.db import get_session
from app.models import User, UserCreate, Token, Session as DBSession, Account
from app.core.security import (
    authenticate_user,
    get_password_hash,
    get_current_user,
)
from pydantic import BaseModel
from typing import Optional
import secrets

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str
    grant_type: Optional[str] = None
    scope: Optional[str] = ""
    client_id: Optional[str] = None
    client_secret: Optional[str] = None

@router.post("/register", response_model=User)
def register_user(user: UserCreate, session: Session = Depends(get_session)):
    db_user = session.exec(select(User).where(User.email == user.email)).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = get_password_hash(user.password)
    db_user = User(email=user.email, name=user.name or user.email.split('@')[0], hashed_password=hashed_password)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    # Create a dummy account for the new user
    db_account = Account(user_id=db_user.id, balance=0.0)
    session.add(db_account)
    session.commit()
    session.refresh(db_account)

    return db_user

@router.post("/login", response_model=Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    username = form_data.username
    password = form_data.password

    user = authenticate_user(session, username, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    session_token = secrets.token_hex(32)
    db_session = DBSession(session_token=session_token, user_id=user.id)
    session.add(db_session)
    session.commit()
    session.refresh(db_session)

    return {"access_token": session_token, "token_type": "bearer"}

# Alternative login endpoint that accepts JSON
@router.post("/login-json", response_model=Token)
def login_for_access_token_json(
    login_request: LoginRequest,
    session: Session = Depends(get_session)
):
    user = authenticate_user(session, login_request.username, login_request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    session_token = secrets.token_hex(32)
    db_session = DBSession(session_token=session_token, user_id=user.id)
    session.add(db_session)
    session.commit()
    session.refresh(db_session)

    return {"access_token": session_token, "token_type": "bearer"}

@router.get("/me", response_model=User)
def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user