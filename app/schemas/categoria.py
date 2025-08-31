from pydantic import BaseModel
from typing import Optional

class CategoriaBase(BaseModel):
    id: str
    nome: str

class CategoriaCreate(BaseModel):
    nome: str

class CategoriaUpdate(BaseModel):
    nome: Optional[str] = None

class CategoriaResponse(CategoriaBase):
    pk_id: int
    
    class Config:
        from_attributes = True

