from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
import services as _services
from services import require_admin
from schemas import Credencial, CredencialUpdate
from typing import List, Optional

credencial = APIRouter()

@credencial.get("/credencial/", response_model=List[Credencial])
async def get_credenciales(aceptada: Optional[bool] = None, enUso: Optional[bool] = None,
                           usuario = Depends(require_admin), db: Session = Depends(get_db)):
    
    credenciales = await _services.get_credenciales(aceptada, enUso, db)

    return credenciales

@credencial.put("/credencial/", response_model=Credencial)
async def update_credencial(credencial_update: CredencialUpdate, usuario = Depends(require_admin) ,db: Session = Depends(get_db)):
    credencial_db = await _services.get_credencial_by_id(credencial_update.idCredencial, db)

    if not credencial_db:
        raise HTTPException(status_code=404, detail="Credencial no encontrada")
    
    credencial_db.aceptada = credencial_update.aceptada
    credencial_db.enUso = credencial_update.enUso

    db.commit()
    db.refresh(credencial_db)

    return credencial_db
