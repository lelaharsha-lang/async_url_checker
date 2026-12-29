from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

db_url = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password="Harsha@123",
    host="localhost",
    port=5432,
    database="Backend_Learing",
)

engine = create_engine(db_url, echo=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    pass
