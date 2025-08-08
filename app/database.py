from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Configuración para MySQL con credenciales root:root
DATABASE_URL = "mysql+pymysql://root:root@localhost/lana-app?charset=utf8mb4"

# Crear el motor de SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Para ver las consultas SQL en consola (útil para desarrollo)
    pool_pre_ping=True,  # Verifica que la conexión esté activa antes de usarla
    pool_recycle=3600  # Recicla conexiones cada hora para evitar timeout
)

# Configurar la fábrica de sesiones
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Base para los modelos
Base = declarative_base()