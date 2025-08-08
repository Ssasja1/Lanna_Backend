from fastapi import APIRouter, Depends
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
