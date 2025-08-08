from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, Date
from datetime import datetime
from .database import Base
from sqlalchemy.orm import relationship
from enum import Enum
from sqlalchemy import Enum as SqlEnum

class TipoTransaccionEnum(str, Enum):
    ingreso = "ingreso"
    egreso = "egreso"


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50))
    apellido_paterno = Column(String(50))  # Cambiado
    apellido_materno = Column(String(50))  # Nuevo campo
    email = Column(String(100), unique=True, index=True)
    password = Column(String(255))
    telefono = Column(String(20))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
# Relaciones (opcional, pero útil para ORM)
    transacciones = relationship("Transaccion", back_populates="usuario")
    pagos_fijos = relationship("PagoFijo", back_populates="usuario")
    ingresos = relationship("Ingreso", back_populates="usuario")
    gastos = relationship("Gasto", back_populates="usuario")


class Categoria(Base):
    __tablename__ = "categorias"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True)
    # descripcion = Column(String(255), nullable=True)  # Eliminado porque no existe en la BD


class Presupuesto(Base):
    __tablename__ = "presupuestos"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    monto_maximo = Column(Float)
    fecha_de_inicio = Column(Date)  # ← cambia de Integer a Date
    fecha_de_termino = Column(Date)  # ← cambia de Integer a Date
    created_at = Column(DateTime, default=datetime.utcnow)
    categoria = relationship("Categoria")
    usuario = relationship("Usuario")
    # Relaciones (opcional, pero útil para ORM)
    # usuario = relationship("Usuario", back_populates="presupuestos")
    # categoria = relationship("Categoria", back_populates="presupuestos")

class Transaccion(Base):
    __tablename__ = "transacciones"
    
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    monto = Column(Float)
    descripcion = Column(String(255))
    fecha = Column(Date)
    tipo = Column(SqlEnum(TipoTransaccionEnum), nullable=False)  # <- nuevo campo: 'ingreso' o 'egreso'

    usuario = relationship("Usuario", back_populates="transacciones")
    categoria = relationship("Categoria")

class PagoFijo(Base):
    __tablename__ = "pagos_fijos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    nombre = Column(String(100), nullable=False)
    monto = Column(Float, nullable=False)
    fecha_pago = Column(Date, nullable=False)  # ← ahora es tipo Date
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)
    activo = Column(Integer, default=1)  # tinyint(1)
    ultimo_pago_realizado = Column(Date, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    usuario = relationship("Usuario", back_populates="pagos_fijos")
    categoria = relationship("Categoria")

class Ingreso(Base):
    __tablename__ = "ingresos"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    monto = Column(Float)
    descripcion = Column(String(255))
    fecha = Column(Date)

    usuario = relationship("Usuario", back_populates="ingresos")
    categoria = relationship("Categoria")

class Gasto(Base):
    __tablename__ = "gastos"
    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    monto = Column(Float)
    descripcion = Column(String(255))
    fecha = Column(Date)

    usuario = relationship("Usuario", back_populates="gastos")
    categoria = relationship("Categoria")
