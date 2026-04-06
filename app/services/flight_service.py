from sqlalchemy.orm import Session
from app.models.flight import Flight


def get_all_flights(db: Session):
    return db.query(Flight).all()