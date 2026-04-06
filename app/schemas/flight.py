from pydantic import BaseModel


class FlightResponse(BaseModel):
    id: int
    departure_airport: str
    arrival_airport: str
    departure_time: str
    duration: str

    model_config = {
        "from_attributes": True
    }