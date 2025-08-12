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

@router.get("/gastos-mensuales/")
async def gastos_mensuales(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user),
    año: Optional[int] = None
):
    query = db.query(
        extract('month', models.Transaccion.fecha).label('mes'),
        func.sum(models.Transaccion.monto).label('total')
    ).filter(
        models.Transaccion.usuario_id == current_user.id,
        models.Transaccion.tipo == 'egreso'
    )
    if año:
        query = query.filter(extract('year', models.Transaccion.fecha) == año)

    query = query.group_by('mes').order_by('mes')
    resultados = query.all()

    meses_nombre = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']

    return [
        {"mes": meses_nombre[int(r.mes) - 1], "gasto": r.total}
        for r in resultados
    ]

@router.get("/resumen-ingresos-gastos/")
async def resumen_ingresos_gastos(
    db: Session = Depends(get_db),
    current_user: models.Usuario = Depends(get_current_user),
    mes: Optional[int] = None,
    año: Optional[int] = None
):
    ingresos_query = db.query(func.sum(models.Transaccion.monto)).filter(
        models.Transaccion.usuario_id == current_user.id,
        models.Transaccion.tipo == 'ingreso'
    )
    gastos_query = db.query(func.sum(models.Transaccion.monto)).filter(
        models.Transaccion.usuario_id == current_user.id,
        models.Transaccion.tipo == 'egreso'
    )

    if mes:
        ingresos_query = ingresos_query.filter(extract('month', models.Transaccion.fecha) == mes)
        gastos_query = gastos_query.filter(extract('month', models.Transaccion.fecha) == mes)
    if año:
        ingresos_query = ingresos_query.filter(extract('year', models.Transaccion.fecha) == año)
        gastos_query = gastos_query.filter(extract('year', models.Transaccion.fecha) == año)

    total_ingresos = ingresos_query.scalar() or 0
    total_gastos = gastos_query.scalar() or 0

    return {"ingresos": total_ingresos, "gastos": total_gastos}