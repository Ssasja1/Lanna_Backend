from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import schemas, models
from app.database import get_db


router = APIRouter(
    prefix="/categorias",
    tags=["Categorías"]
)

@router.get("/", response_model=List[schemas.CategoriaOut])
async def listar_categorias(db: Session = Depends(get_db)):
    return db.query(models.Categoria).all()

# ✅ Obtener una categoría por ID
@router.get("/{categoria_id}", response_model=schemas.CategoriaOut)
async def obtener_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = db.query(models.Categoria).filter(models.Categoria.id == categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

# ✅ Crear categoría
@router.post("/", response_model=schemas.CategoriaOut, status_code=201)
async def crear_categoria(categoria: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    # Evitar duplicados por nombre
    existe = db.query(models.Categoria).filter(models.Categoria.nombre == categoria.nombre).first()
    if existe:
        raise HTTPException(status_code=400, detail="La categoría ya existe")

    nueva_categoria = models.Categoria(
        nombre=categoria.nombre
    )
    db.add(nueva_categoria)
    db.commit()
    db.refresh(nueva_categoria)
    return nueva_categoria

# ✅ Actualizar categoría
@router.put("/{categoria_id}", response_model=schemas.CategoriaOut)
async def actualizar_categoria(categoria_id: int, categoria_data: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    categoria = db.query(models.Categoria).filter(models.Categoria.id == categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    categoria.nombre = categoria_data.nombre
    db.commit()
    db.refresh(categoria)
    return categoria

# ✅ Eliminar categoría
@router.delete("/{categoria_id}", status_code=204)
async def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    categoria = db.query(models.Categoria).filter(models.Categoria.id == categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    db.delete(categoria)
    db.commit()
    return None
