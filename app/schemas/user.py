from pydantic import BaseModel


class MilesResponse(BaseModel):
    phone: str
    miles: int