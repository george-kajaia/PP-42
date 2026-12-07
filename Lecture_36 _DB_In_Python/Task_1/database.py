from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

database_url = "postgresql+psycopg://postgres:password@localhost:5432/library"

engine = create_engine(database_url, echo=True)


class Base(DeclarativeBase):
    pass