from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List, TYPE_CHECKING
from config.db import Base
from models import Credencial

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models import Credencial


class Estudiante(Base):
    __tablename__ = "estudiante"

    numControl: Mapped[str] = mapped_column(String(10), primary_key=True)
    CURP: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    apPaterno: Mapped[str] = mapped_column(String(20), nullable=False)
    apMaterno: Mapped[str] = mapped_column(String(20), nullable=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)
    semestre: Mapped[int] = mapped_column(nullable=True)
    carrera: Mapped[str] = mapped_column(String(50), nullable=False)

    #relacion, cada estudiante puede tener una credencial asociada
    idCredencial: Mapped[Optional[str]] = mapped_column(String(20), ForeignKey("credencial.idCredencial"), nullable=True)
    Credencial: Mapped[Optional["Credencial"]] = relationship(back_populates="Estudiante")