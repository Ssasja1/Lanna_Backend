from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy.orm import joinedload

from app import schemas, models
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(
    prefix="/transacciones",
    tags=["Transacciones"]
)

@router.post("/", response_model=schemas.TransaccionOut)
async def crear_transaccion(
    transaccion: schemas.TransaccionCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    db_transaccion = models.Transaccion(usuario_id=current_user.id, **transaccion.dict())
    db.add(db_transaccion)
    db.commit()
    db.refresh(db_transaccion)
    return db_transaccion

@router.get("/", response_model=List[schemas.TransaccionOut])
async def listar_transacciones(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    return (
        db.query(models.Transaccion)
        .options(joinedload(models.Transaccion.categoria))  # ← carga la relación
        .filter_by(usuario_id=current_user.id)
        .order_by(models.Transaccion.fecha.desc())
        .all()
    )

@router.put("/{transaccion_id}", response_model=schemas.TransaccionOut)
async def actualizar_transaccion(
    transaccion_id: int,
    datos: schemas.TransaccionCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    transaccion = db.query(models.Transaccion).filter_by(id=transaccion_id, usuario_id=current_user.id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    for key, value in datos.dict().items():
        setattr(transaccion, key, value)
    db.commit()
    db.refresh(transaccion)
    return transaccion

@router.delete("/{transaccion_id}", status_code=204)
async def eliminar_transaccion(
    transaccion_id: int,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    transaccion = db.query(models.Transaccion).filter_by(id=transaccion_id, usuario_id=current_user.id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    db.delete(transaccion)
    db.commit()
