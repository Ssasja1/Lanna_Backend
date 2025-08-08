from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from datetime import date  # Añade esto al inicio de schemas.py
from .models import TipoTransaccionEnum  # Asegúrate de que este enum esté definido en tu archivo models.py

class UsuarioBase(BaseModel):
    nombre: str
    apellido_paterno: str  # Cambiado
    apellido_materno: str  # Nuevo campo
    email: EmailStr
    telefono: str

class UsuarioCreate(UsuarioBase):
    password: str

class UsuarioLogin(BaseModel):  # <-- Nueva clase añadida
    email: EmailStr
    password: str

class UsuarioOut(UsuarioBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


#Login
class UsuarioLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str | None = None

class CategoriaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None

class CategoriaCreate(CategoriaBase):
    pass

class CategoriaOut(CategoriaBase):
    id: int
    nombre: str
    
class Config:
    from_attributes = True

class PresupuestoBase(BaseModel):
    categoria_id: int
    monto_maximo: float
    fecha_de_inicio: date  
    fecha_de_termino: date

class PresupuestoCreate(PresupuestoBase):
    pass

class PresupuestoOut(PresupuestoBase):
    id: int
    usuario_id: int
    created_at: datetime
    
    class Config:
        orm_mode = True

class PresupuestoConCategoria(PresupuestoOut):
    categoria: CategoriaOut


class PresupuestoUpdate(BaseModel):
    categoria_id: Optional[int] = None
    monto_maximo: Optional[float] = None
    fecha_de_inicio: Optional[date] = None
    fecha_de_termino: Optional[date] = None

# app/schemas.py

class TransaccionBase(BaseModel):
    categoria_id: int
    monto: float
    descripcion: Optional[str]
    fecha: date
    tipo: TipoTransaccionEnum # 'ingreso' o 'egreso'

class TransaccionCreate(TransaccionBase):
    pass

class TransaccionOut(TransaccionBase):
    id: int
    categoria: Optional[CategoriaOut]  # ← importante

    class Config:
        orm_mode = True

class PagoFijoBase(BaseModel):
    nombre: str
    monto: float
    fecha_pago: date  # ← ahora es tipo date completo (día, mes, año)
    categoria_id: int
    activo: Optional[bool] = True
    ultimo_pago_realizado: Optional[date] = None

class PagoFijoCreate(PagoFijoBase):
    pass

class PagoFijoOut(PagoFijoBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True



