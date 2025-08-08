from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import extract, func
from typing import Optional

from app import models
from app.database import get_db
from app.auth import get_current_user

router = APIRouter(
    prefix="/graficas",
    tags=["Gráficas"]
)

@router.get("/ingresos-por-categoria/")
async def ingresos_por_categoria(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user),
    mes: Optional[int] = None,
    año: Optional[int] = None
):
    query = db.query(
        models.Categoria.nombre.label("categoria"),
        func.sum(models.Transaccion.monto).label("total")
    ).join(
        models.Categoria, models.Transaccion.categoria_id == models.Categoria.id
    ).filter(
        models.Transaccion.usuario_id == current_user.id,
        models.Transaccion.tipo == 'ingreso'
    )
    if mes:
        query = query.filter(extract('month', models.Transaccion.fecha) == mes)
    if año:
        query = query.filter(extract('year', models.Transaccion.fecha) == año)

    query = query.group_by(models.Categoria.nombre)
    resultados = query.all()

    return [{"categoria": r.categoria, "total": r.total} for r in resultados]


@router.get("/gastos-por-categoria/")
async def gastos_por_categoria(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user),
    mes: Optional[int] = None,
    año: Optional[int] = None
):
    query = db.query(
        models.Categoria.nombre.label("categoria"),
        func.sum(models.Transaccion.monto).label("total")
    ).join(
        models.Categoria, models.Transaccion.categoria_id == models.Categoria.id
    ).filter(
        models.Transaccion.usuario_id == current_user.id,
        models.Transaccion.tipo == 'egreso'
    )
    if mes:
        query = query.filter(extract('month', models.Transaccion.fecha) == mes)
    if año:
        query = query.filter(extract('year', models.Transaccion.fecha) == año)

    query = query.group_by(models.Categoria.nombre)
    resultados = query.all()

    return [{"categoria": r.categoria, "total": r.total} for r in resultados]
