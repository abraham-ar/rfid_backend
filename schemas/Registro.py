from pydantic import BaseModel, Field
from datetime import datetime

class _RegistroBase(BaseModel):
    #datos generales
    tipo: str
    fecha: datetime | None = Field(default_factory=datetime.now)
    idCredencial: str

class Registro(_RegistroBase):
    id: int
    
    model_config = {"from_attributes": True}

class RegistroResponse(_RegistroBase):
    id: int
    nombre: str
    apPaterno: str
    apMaterno: str

    model_config = {"from_attributes": True}

class RegistroCreate(_RegistroBase): #datos de registro
    idPlaca: str

