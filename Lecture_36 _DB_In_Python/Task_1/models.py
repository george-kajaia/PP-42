from decimal import Decimal
from sqlalchemy import String, Numeric, false
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    author: Mapped[str] = mapped_column(String(100))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    published_year: Mapped[int] = mapped_column()
    in_stock: Mapped[bool] = mapped_column(
        default=False,
        server_default=false()
    )