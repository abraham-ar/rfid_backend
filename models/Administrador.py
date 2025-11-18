from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from config.db import Base
import passlib.hash as _hash
from typing import List
#from models import Cita, Notificacion_Admin, FechaDisponible
from typing import TYPE_CHECKING

class Administrador(Base):
    __tablename__ = "administrador"

    usuario : Mapped[str] = mapped_column(String(20), primary_key=True)
    hashed_password : Mapped[str] = mapped_column(String(100), nullable=False)

    def verify_password(self, password: str):
        return _hash.bcrypt.verify(password, self.hashed_password)