from pydantic import BaseModel
from typing import Optional

class CentroTreinamentoBase(BaseModel):
    id: str
    nome: str
    endereco: str
    proprietario: str

class CentroTreinamentoCreate(BaseModel):
    nome: str
    endereco: str
    proprietario: str

class CentroTreinamentoUpdate(BaseModel):
    nome: Optional[str] = None
    endereco: Optional[str] = None
    proprietario: Optional[str] = None

class CentroTreinamentoResponse(CentroTreinamentoBase):
    pk_id: int
    
    class Config:
        from_attributes = True

