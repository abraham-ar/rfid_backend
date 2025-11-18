from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from config.db import get_db
import services as _services

auth = APIRouter()

@auth.post("/auth/login/admin")
async def loginAdministrador(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    admin = await _services.authenticate_administrador(form_data.username, form_data.password, db)

    if not admin:
        raise HTTPException(status_code=401, detail="Credenciales de administrador no validas")
    
    return await _services.create_token(data={"sub": str(admin.usuario), "role": "administrador"})

@auth.post("/auth/login/estudiante")
async def loginEstudiante(form_data: OAuth2PasswordRequestForm = Depends() ,db: Session = Depends(get_db)):
    estudiante = await _services.authenticate_estudiante(form_data.username, form_data.password, db)

    if not estudiante:
        raise HTTPException(status_code=401, detail="Credenciales del estudiante no validas")
    
    return await _services.create_token(data={"sub": str(estudiante.numControl), "role": "estudiante"})

@auth.get("/auth/me")
async def auth_me(user = Depends(_services.require_user)):
    return user
