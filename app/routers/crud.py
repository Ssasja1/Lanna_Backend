from sqlalchemy.orm import Session
from . import models, schemas
from passlib.hash import bcrypt

def crear_usuario(db: Session, usuario: schemas.UsuarioCreate):
    hashed_password = bcrypt.hash(usuario.password)
    db_usuario = models.Usuario(
        nombre=usuario.nombre,
        apellido=usuario.apellido,
        email=usuario.email,
        password=hashed_password,
        telefono=usuario.telefono
    )
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario
