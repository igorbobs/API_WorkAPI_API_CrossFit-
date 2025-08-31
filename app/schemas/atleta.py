from pydantic import BaseModel, validator
from typing import Optional
import uuid

class AtletaBase(BaseModel):
    id: str
    nome: str
    cpf: str
    idade: int
    peso: float
    altura: float
    sexo: str
    categoria_id: int
    centro_treinamento_id: int

class AtletaCreate(BaseModel):
    nome: str
    cpf: str
    idade: int
    peso: float
    altura: float
    sexo: str
    categoria_id: int
    centro_treinamento_id: int
    
    @validator('cpf')
    def validate_cpf(cls, v):
        # Remove caracteres não numéricos
        cpf = ''.join(filter(str.isdigit, v))
        if len(cpf) != 11:
            raise ValueError('CPF deve ter 11 dígitos')
        return cpf
    
    @validator('sexo')
    def validate_sexo(cls, v):
        if v.upper() not in ['M', 'F']:
            raise ValueError('Sexo deve ser M ou F')
        return v.upper()

class AtletaUpdate(BaseModel):
    nome: Optional[str] = None
    cpf: Optional[str] = None
    idade: Optional[int] = None
    peso: Optional[float] = None
    altura: Optional[float] = None
    sexo: Optional[str] = None
    categoria_id: Optional[int] = None
    centro_treinamento_id: Optional[int] = None

class AtletaResponse(AtletaBase):
    pk_id: int
    
    class Config:
        from_attributes = True

# Schema customizado para o GET all conforme solicitado
class AtletaCustomResponse(BaseModel):
    nome: str
    centro_treinamento: str
    categoria: str
    
    class Config:
        from_attributes = True

