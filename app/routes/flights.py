from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.flight import FlightResponse
from app.services.flight_service import get_all_flights

router = APIRouter(prefix="/flights", tags=["Flights"])


@router.get("/", response_model=list[FlightResponse])
def read_flights(db: Session = Depends(get_db)):
    return get_all_flights(db)