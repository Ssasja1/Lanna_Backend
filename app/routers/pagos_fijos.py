from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, models
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(
    prefix="/pagos-fijos",
    tags=["Pagos Fijos"]
)

@router.post("/", response_model=schemas.PagoFijoOut)
async def crear_pago_fijo(
    pago: schemas.PagoFijoCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    db_pago = models.PagoFijo(usuario_id=current_user.id, **pago.dict())
    db.add(db_pago)
    db.commit()
    db.refresh(db_pago)
    return db_pago

@router.get("/", response_model=List[schemas.PagoFijoOut])
async def listar_pagos_fijos(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    return db.query(models.PagoFijo).filter_by(usuario_id=current_user.id).all()

@router.put("/{pago_id}", response_model=schemas.PagoFijoOut)
async def actualizar_pago_fijo(
    pago_id: int,
    datos: schemas.PagoFijoCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    pago = db.query(models.PagoFijo).filter_by(id=pago_id, usuario_id=current_user.id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago fijo no encontrado")
    for key, value in datos.dict().items():
        setattr(pago, key, value)
    db.commit()
    db.refresh(pago)
    return pago

@router.delete("/{pago_id}", status_code=204)
async def eliminar_pago_fijo(
    pago_id: int,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    pago = db.query(models.PagoFijo).filter_by(id=pago_id, usuario_id=current_user.id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago fijo no encontrado")
    db.delete(pago)
    db.commit()
