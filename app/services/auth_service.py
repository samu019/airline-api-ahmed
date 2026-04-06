from sqlalchemy.orm import Session
from app.models.user import User
from app.utils.security import verify_password, create_access_token


def authenticate_user(db: Session, phone: str, password: str):
    user = db.query(User).filter(User.phone == phone).first()

    if not user:
        return None

    if not verify_password(password, user.password_hash):
        return None

    return user


def login_user(db: Session, phone: str, password: str):
    user = authenticate_user(db, phone, password)

    if not user:
        return None

    access_token = create_access_token(data={"sub": user.phone})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }