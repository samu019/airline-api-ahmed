from app.models.user import User


def get_user_miles(user: User):
    return {
        "phone": user.phone,
        "miles": user.miles
    }