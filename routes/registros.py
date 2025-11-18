from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from config.db import get_db
import services as _services
from services import require_admin, require_user
from schemas import RegistroResponse, Registro
from typing import List

registros = APIRouter()

@registros.get("/registros", response_model=List[RegistroResponse])
async def loginAdministrador(usuario = Depends(require_admin), db: Session = Depends(get_db)):
    registros = await _services.get_registros(db)

    return registros

@registros.get("/registros/estudiante/{id}", response_model=List[Registro])
async def loginEstudiante(id: str, usuario = Depends(require_user) ,db: Session = Depends(get_db)):
    estudiante_db = await _services.get_estudiante_by_numControl(id, db)

    if not estudiante_db:
        raise HTTPException(status_code=401, detail="Estudiante no encontrado")
    
    registros = await _services.get_registros_by_credencial(estudiante_db.idCredencial, db)

    return registros
