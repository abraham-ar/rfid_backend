from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import get_db
from datetime import datetime, timedelta, date
import services as _services
from models import Registro as Registro_db, Placa, Credencial as Credencial_db
from schemas import Registro, RegistroCreate, CredencialCreate

rfid = APIRouter()

#Crear un nuevo registro de entrada/salida
@rfid.post("/rfid/event")
async def crear_registro(registro: RegistroCreate, db: Session = Depends(get_db)):

    placa = db.query(Placa).filter(Placa.clave == registro.idPlaca).first()

    if not placa:
        raise HTTPException(status_code=403, detail="No autorizado: Placa inválida")
    
    credencial_db = await _services.get_credencial_by_id(registro.idCredencial, db)

    if not credencial_db:
        raise HTTPException(status_code=404, detail="Credencial no registrada")
    
    registro_obj = Registro_db(
        tipo = registro.tipo,
        fecha = registro.fecha,
        idCredencial = registro.idCredencial
    )    

    db.add(registro_obj)
    db.flush()
    db.commit()

    nombre = credencial_db.Estudiante.nombre

    #db.refresh(registro_obj)
    return {"message": f"Bienvenido {nombre}"}

#Registrar una nueva credencial RFID
@rfid.post("/rfid/register")
async def registrar_credencial(credencial: CredencialCreate, db: Session = Depends(get_db)):

    placa = db.query(Placa).filter(Placa.clave == credencial.idPlaca).first()

    if not placa:
        raise HTTPException(status_code=403, detail="No autorizado: Placa inválida")
    
    credencial_db = await _services.get_credencial_by_id(credencial.idCredencial, db)

    if credencial_db:
        raise HTTPException(status_code=404, detail="La credencial ya ha sido registrada")
    

    credencial_obj = Credencial_db(
        idCredencial = credencial.idCredencial,
        aceptada = False,
        enUso = False
    )    

    db.add(credencial_obj)
    db.flush()
    db.commit()

    #db.refresh(registro_obj)
    return {"message": f"Credencial registrada con exito"}
