from config.db import Base, engine
from sqlalchemy.orm import Session, selectinload, joinedload
from models import Administrador, Estudiante, Registro, Credencial , Placa
from datetime import datetime, timedelta, date
import jwt as _jwt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status, Header
from config.db import get_db
from sqlalchemy import func
from schemas import RegistroResponse

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

JWT_SECRET = "myjwtsecret"
ACCESS_TOKEN_EXPIRE = 30

def create_database():
    return Base.metadata.create_all(bind=engine)

#AUTHENTICATION METHODS
async def authenticate_estudiante(numControl: str, CURP: str, db: Session):
    estudiante_db = await get_estudiante_by_numControl(numControl, db)
    if not estudiante_db:
        return False
    # Aquí deberías verificar la contraseña hasheada
    if not estudiante_db.CURP == CURP:
        return False
    return estudiante_db

async def authenticate_administrador(usuario: str, password: str, db: Session):
    administrador_db = await get_administrador_by_usuario(usuario, db)
    if not administrador_db:
        return False
    if not administrador_db.verify_password(password):
        return False
    return administrador_db

async def get_estudiante_by_numControl(numControl: str, db: Session):
    return db.query(Estudiante).filter(Estudiante.numControl == numControl).first()

async def get_estudiantes(db: Session):
    return db.query(Estudiante).order_by(Estudiante.numControl).all()

async def get_administrador_by_usuario(usuario: str, db: Session):
    return db.query(Administrador).filter(Administrador.usuario == usuario).first()

async def get_credencial_by_id(idCredencial: str, db: Session):
    return db.query(Credencial).filter(Credencial.idCredencial == idCredencial).first()

async def get_registros(db: Session):
    query = (
        db.query(
            Registro.id,
            Registro.tipo,
            Registro.fecha,
            Registro.idCredencial,
            Estudiante.nombre,
            Estudiante.apPaterno,
            Estudiante.apMaterno
        )
        .join(Credencial, Registro.idCredencial == Credencial.idCredencial)
        .join(Estudiante, Credencial.idCredencial == Estudiante.idCredencial)
        .all()
    )

    # Convertir cada fila a RegistroResponse
    return [RegistroResponse(**row._mapping) for row in query]

async def get_registros_by_credencial(idCredencial: str, db: Session):
    return db.query(Registro).filter(Registro.idCredencial == idCredencial).order_by(Registro.fecha).all()

async def get_credenciales(aceptada: bool, enUso: bool, db: Session):
    query = db.query(Credencial)

    if aceptada is not None:
        query = query.filter(Credencial.aceptada == aceptada)

    if enUso is not None:
        query = query.filter(Credencial.enUso == enUso)

    return query.all()

#JWT
#metodo usado para crear el JWT
async def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE)
    to_encode.update({"exp": expire})
    token = _jwt.encode(to_encode, JWT_SECRET, algorithm="HS256")

    return dict(access_token = token, token_type="bearer")

#metodo para validar el token JWT del estudiante
def verificar_jwt(token: str, rol_requerido: str | None = None):
    try:
        payload = _jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except _jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El token ha expirado",
        )
    except _jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido",
        )

    # Verificación de rol
    if rol_requerido and payload.get("role") != rol_requerido:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Se requiere rol '{rol_requerido}'"
        )

    return payload

def get_current_user(
    authorization: str = Header(...),
    rol_requerido: str | None = None
):
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token no proporcionado o formato inválido"
        )

    token = authorization.split(" ")[1]
    payload = verificar_jwt(token, rol_requerido)
    return payload

def require_estudiante(authorization: str = Header(...)):
    return get_current_user(authorization, rol_requerido="estudiante")

def require_user(authorization: str = Header(...)):
    return get_current_user(authorization, rol_requerido=None)

def require_admin(authorization: str = Header(...)):
    return get_current_user(authorization, rol_requerido="administrador")
