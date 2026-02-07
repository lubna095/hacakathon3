from app.db import get_session, create_db_and_tables
from app.models import User
from app.core.security import get_password_hash
from sqlmodel import Session, select


def main():
    create_db_and_tables()
    print("Database tables created.")

    with next(get_session()) as session:
        user = session.exec(select(User).where(User.email == "test@example.com")).first()
        if not user:
            hashed_password = get_password_hash("testpassword")
            user = User(email="test@example.com", hashed_password=hashed_password)
            session.add(user)
            session.commit()
            print("Test user created.")
        else:
            print("Test user already exists.")

if __name__ == "__main__":
    main()