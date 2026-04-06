from fastapi import APIRouter, Depends

from app.models.user import User
from app.schemas.user import MilesResponse
from app.services.user_service import get_user_miles
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/miles", response_model=MilesResponse)
def read_my_miles(current_user: User = Depends(get_current_user)):
    return get_user_miles(current_user)