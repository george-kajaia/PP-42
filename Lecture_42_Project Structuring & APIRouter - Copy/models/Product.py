from sqlalchemy.orm import Mapped, mapped_column
from core.database import Base
from sqlalchemy import String, Float


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    proce: Mapped[float] = mapped_column(Float, nullable=False)