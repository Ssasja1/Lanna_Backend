from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import extract
from typing import List, Optional

from app import schemas, models
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(
    prefix="/presupuestos",
    tags=["Presupuestos"]
)

@router.post("/", response_model=schemas.PresupuestoOut)
async def crear_presupuesto(
    presupuesto: schemas.PresupuestoCreate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    categoria = db.query(models.Categoria).filter(models.Categoria.id == presupuesto.categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    if presupuesto.fecha_de_inicio > presupuesto.fecha_de_termino:
        raise HTTPException(status_code=400, detail="La fecha de inicio no puede ser mayor a la de término")
    db_presupuesto = models.Presupuesto(
        usuario_id=current_user.id,
        categoria_id=presupuesto.categoria_id,
        monto_maximo=presupuesto.monto_maximo,
        fecha_de_inicio=presupuesto.fecha_de_inicio,
        fecha_de_termino=presupuesto.fecha_de_termino
    )
    db.add(db_presupuesto)
    db.commit()
    db.refresh(db_presupuesto)
    return db_presupuesto

@router.get("/", response_model=List[schemas.PresupuestoConCategoria])
async def listar_presupuestos(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user),
    mes: Optional[int] = None,
    año: Optional[int] = None
):
    query = db.query(models.Presupuesto).options(joinedload(models.Presupuesto.categoria)).filter(
        models.Presupuesto.usuario_id == current_user.id
    )
    if mes:
        query = query.filter(extract('month', models.Presupuesto.fecha_de_inicio) == mes)
    if año:
        query = query.filter(extract('year', models.Presupuesto.fecha_de_inicio) == año)
    return query.order_by(models.Presupuesto.created_at.desc()).all()

@router.put("/{presupuesto_id}", response_model=schemas.PresupuestoOut)
async def actualizar_presupuesto(
    presupuesto_id: int,
    presupuesto_actualizado: schemas.PresupuestoUpdate,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    presupuesto = db.query(models.Presupuesto).filter_by(id=presupuesto_id, usuario_id=current_user.id).first()
    if not presupuesto:
        raise HTTPException(status_code=404, detail="Presupuesto no encontrado")
    if presupuesto_actualizado.categoria_id:
        categoria = db.query(models.Categoria).filter_by(id=presupuesto_actualizado.categoria_id).first()
        if not categoria:
            raise HTTPException(status_code=404, detail="Categoría no válida")
        presupuesto.categoria_id = presupuesto_actualizado.categoria_id
    if presupuesto_actualizado.monto_maximo is not None:
        presupuesto.monto_maximo = presupuesto_actualizado.monto_maximo
    if presupuesto_actualizado.fecha_de_inicio:
        presupuesto.fecha_de_inicio = presupuesto_actualizado.fecha_de_inicio
    if presupuesto_actualizado.fecha_de_termino:
        presupuesto.fecha_de_termino = presupuesto_actualizado.fecha_de_termino
    db.commit()
    db.refresh(presupuesto)
    return presupuesto

@router.delete("/{presupuesto_id}", status_code=204)
async def eliminar_presupuesto(
    presupuesto_id: int,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    presupuesto = db.query(models.Presupuesto).filter_by(id=presupuesto_id, usuario_id=current_user.id).first()
    if not presupuesto:
        raise HTTPException(status_code=404, detail="Presupuesto no encontrado")
    db.delete(presupuesto)
    db.commit()

@router.get("/{presupuesto_id}", response_model=schemas.PresupuestoConCategoria)
async def obtener_presupuesto(
    presupuesto_id: int,
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user)
):
    presupuesto = (
        db.query(models.Presupuesto)
        .options(joinedload(models.Presupuesto.categoria))
        .filter_by(id=presupuesto_id, usuario_id=current_user.id)
        .first()
    )
    if not presupuesto:
        raise HTTPException(status_code=404, detail="Presupuesto no encontrado")
    return presupuesto
