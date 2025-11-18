from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column
from config.db import Base

class Placa(Base):
    __tablename__ = "placa"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    clave: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    