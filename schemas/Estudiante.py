from pydantic import BaseModel, EmailStr, SecretStr
from datetime import date

class _EstudianteBase(BaseModel):
    #datos generales
    numControl: str
    CURP: str
    apPaterno: str
    apMaterno: str | None = None
    nombre: str
    

class Estudiante(_EstudianteBase):
    semestre: int | None = None
    carrera: str
    idCredencial: str | None = None

    model_config = {"from_attributes": True}

class EstudianteCreate(_EstudianteBase): #datos de registro
    semestre: int | None = None
    carrera: str