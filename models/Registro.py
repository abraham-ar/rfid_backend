from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import Optional, TYPE_CHECKING
from config.db import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models import Credencial


class Registro(Base):
    __tablename__ = "registro"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tipo: Mapped[str] = mapped_column(String(10), nullable=False)
    fecha: Mapped[datetime] = mapped_column(nullable=False)

    #cada registro esta asociado a una credencial
    idCredencial: Mapped[str] = mapped_column(String(20), ForeignKey("credencial.idCredencial"), nullable=False)
    Credencial: Mapped["Credencial"] = relationship(back_populates="Registro")