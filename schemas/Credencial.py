from pydantic import BaseModel

class _CredencialBase(BaseModel):
    #datos generales
    idCredencial: str

class Credencial(_CredencialBase):
    aceptada: bool
    enUso: bool
    model_config = {"from_attributes": True}

class CredencialUpdate(_CredencialBase):
    aceptada: bool
    enUso: bool

class CredencialID(_CredencialBase):
    pass

class CredencialCreate(_CredencialBase): #datos de registro
    idPlaca: str