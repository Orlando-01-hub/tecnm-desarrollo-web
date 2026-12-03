from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime

# ---------------- CATEGORÍA ----------------
class CategoriaBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=50, description="Nombre de la categoría")
    descripcion: Optional[str] = Field(None, max_length=200)
    color: str = Field(..., pattern=r'^#[A-Fa-f0-9]{6}$', description="Color en formato hexadecimal")

class CategoriaCreate(CategoriaBase):
    pass

class Categoria(CategoriaBase):
    id: int
    usuario_id: int

# ---------------- GASTO ----------------
class GastoBase(BaseModel):
    monto: float = Field(..., gt=0, description="Monto del gasto, debe ser mayor a 0")
    descripcion: str = Field(..., min_length=1, max_length=255)
    fecha: str = Field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d"))

    @field_validator('monto')
    def monto_positivo(cls, v):
        if v <= 0:
            raise ValueError("El monto debe ser mayor a 0")
        return v

class GastoCreate(GastoBase):
    pass

class Gasto(GastoBase):
    id: int
    categoria_id: int
