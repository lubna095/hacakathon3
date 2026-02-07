from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
import bcrypt
from sqlmodel import Session, select

from app.db import get_session
from app.models import User, Session as DBSession # Renamed to avoid conflict with sqlmodel.Session
from app.core.config import settings # Import settings to get SECRET_KEY

def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Truncate password to 72 bytes to match the hashing behavior
    truncated_password = plain_password[:72] if len(plain_password.encode('utf-8')) > 72 else plain_password
    # bcrypt expects bytes, so encode the password
    password_bytes = truncated_password.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8') if isinstance(hashed_password, str) else hashed_password
    return bcrypt.checkpw(password_bytes, hashed_bytes)

def get_password_hash(password: str) -> str:
    # Truncate password to 72 bytes to avoid bcrypt limitation
    # Bcrypt has a maximum password length of 72 bytes
    truncated_password = password[:72] if len(password.encode('utf-8')) > 72 else password
    # bcrypt expects bytes, so encode the password
    password_bytes = truncated_password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    # Return as string
    return hashed.decode('utf-8')

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login") # Changed from HTTPBearer

def get_current_user(session: Session = Depends(get_session), token: str = Depends(oauth2_scheme)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    db_session = session.exec(select(DBSession).where(DBSession.session_token == token)).first()
    if not db_session:
        raise credentials_exception
        
    user = session.get(User, db_session.user_id)
    if user is None:
        raise credentials_exception
    return user

def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    user = session.exec(select(User).where(User.email == email)).first()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user
