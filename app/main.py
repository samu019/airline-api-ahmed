from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app.models.flight import Flight
from app.models.user import User
from app.routes.flights import router as flights_router
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.utils.security import hash_password

app = FastAPI(
    title="Airline API - Газмельсид Ахмед",
    description="API de aerolínea desarrollada por Газмельсид Ахмед",
    version="1.0.0"
)

# Crear tablas en PostgreSQL
Base.metadata.create_all(bind=engine)


def seed_data():
    db: Session = SessionLocal()

    try:
        flights_count = db.query(Flight).count()
        users_count = db.query(User).count()

        # ✈️ VUELOS (Rusia + Sudán + tu nombre)
        if flights_count == 0:
            flights = [
                Flight(
                    id=1,
                    departure_airport="Москва (Шереметьево)",
                    arrival_airport="Санкт-Петербург (Пулково)",
                    departure_time="10:00",
                    duration="1:30"
                ),
                Flight(
                    id=2,
                    departure_airport="Новосибирск (Толмачево)",
                    arrival_airport="Казань",
                    departure_time="11:20",
                    duration="3:10"
                ),
                Flight(
                    id=3,
                    departure_airport="Сочи",
                    arrival_airport="Москва (Внуково)",
                    departure_time="09:05",
                    duration="2:30"
                ),
                Flight(
                    id=4,
                    departure_airport="Хартум (Sudan)",
                    arrival_airport="Москва (Газмельсид Ахмед Airport)",
                    departure_time="14:00",
                    duration="6:45"
                ),
            ]
            db.add_all(flights)

        # 👤 USUARIOS
        if users_count == 0:
            users = [
                User(
                    id=1,
                    phone="+7957285726",
                    password_hash=hash_password("aercd112"),
                    miles=123
                ),
                User(
                    id=2,
                    phone="+7957385621",
                    password_hash=hash_password("okliuj91"),
                    miles=91
                ),
                User(
                    id=3,
                    phone="+79175715718",
                    password_hash=hash_password("09ikjhbn12"),
                    miles=192
                ),
            ]
            db.add_all(users)

        db.commit()

    finally:
        db.close()


# Insertar datos iniciales
seed_data()

# Rutas
app.include_router(flights_router)
app.include_router(auth_router)
app.include_router(users_router)


@app.get("/")
def root():
    return {
        "message": "Airline API by Газмельсид Ахмед is running"
    }