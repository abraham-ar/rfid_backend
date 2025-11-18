from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from config.db import get_db
from passlib.hash import bcrypt
from datetime import datetime, timedelta, date
import services as _services
from typing import List
from services import require_admin
from models import Estudiante as Estudiante_db
from schemas import EstudianteCreate, Estudiante, CredencialID

estudiante = APIRouter()

#Crear un nuevo estudiante
@estudiante.post("/estudiante")
async def crearEstudiante(estudianteNuevo: EstudianteCreate, usuario = Depends(require_admin), db: Session = Depends(get_db)):
    estudiante_db = await _services.get_estudiante_by_numControl(estudianteNuevo.numControl, db)

    if estudiante_db:
        raise HTTPException(status_code=401, detail="Ya existe un estudiante con este numero de control")
    
    estudiante_obj = Estudiante_db(
        numControl = estudianteNuevo.numControl,
        CURP = estudianteNuevo.CURP,
        apPaterno = estudianteNuevo.apPaterno,
        apMaterno = estudianteNuevo.apMaterno,
        nombre = estudianteNuevo.nombre,
        semestre = estudianteNuevo.semestre,
        carrera = estudianteNuevo.carrera
    )

    db.add(estudiante_obj)
    db.flush()
    db.commit()
    db.refresh(estudiante_obj)
    return estudiante_obj

#Obtener todos los estudiantes
@estudiante.get("/estudiante", response_model=List[Estudiante])
async def getEstudiantes(usuario=Depends(require_admin), db: Session = Depends(get_db)):
    estudiantes = await _services.get_estudiantes(db)
    
    return estudiantes

# Obtener información de un estudiante por su numControl
@estudiante.get("/estudiante/{id}", response_model=Estudiante)
async def getEstudiante(id: str, usuario=Depends(require_admin), db: Session = Depends(get_db)):
    estudiante_db = await _services.get_estudiante_by_numControl(id, db)
    if not estudiante_db:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    return estudiante_db

@estudiante.put("/estudiante/{id}/credencial")
async def asignaCredencial(id: str, credencialToAsignar: CredencialID,usuario=Depends(require_admin), db : Session = Depends(get_db)):
    estudiante_db = await _services.get_estudiante_by_numControl(id, db)
    credencial_db = await _services.get_credencial_by_id(credencialToAsignar.idCredencial, db)

    if not estudiante_db:
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    
    if not credencial_db:
        raise HTTPException(status_code=404, detail="Credencial no encontrada")
    
    if credencial_db.enUso:
        raise HTTPException(status_code=400, detail="La credencial ya está en uso por otro estudiante")

    if not credencial_db.aceptada:
        raise HTTPException(status_code=400, detail="La credencial aun no ha sido aceptada")

    estudiante_db.idCredencial = credencial_db.idCredencial
    credencial_db.enUso = True

    db.flush()
    db.commit()
    db.refresh(estudiante_db)
    db.refresh(credencial_db)

    return {"mensaje": "Credencial asignada correctamente"}