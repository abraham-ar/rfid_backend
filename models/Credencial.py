from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List, TYPE_CHECKING
from config.db import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models import Estudiante, Registro


class Credencial(Base):
    __tablename__ = "credencial"

    idCredencial: Mapped[String] = mapped_column(String(20), primary_key=True)
    aceptada: Mapped[bool] = mapped_column(nullable=False, default=False)
    enUso: Mapped[bool] = mapped_column(nullable=False, default=False)
    
    #relacion, una credencial puede estar asociada a un estudiante
    Estudiante: Mapped[Optional["Estudiante"]] = relationship(back_populates="Credencial")

    #relacion con registros, una credencial puede tener varios registros asociados
    Registro: Mapped[List["Registro"]] = relationship(back_populates="Credencial")