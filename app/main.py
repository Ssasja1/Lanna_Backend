from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine

from app.routers import (
    usuarios,
    categorias,
    presupuestos,
    transacciones,
    pagos_fijos,
    graficas
)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# Routers
app.include_router(usuarios.router)
app.include_router(categorias.router)
app.include_router(presupuestos.router)
app.include_router(transacciones.router)
app.include_router(pagos_fijos.router)
app.include_router(graficas.router)
