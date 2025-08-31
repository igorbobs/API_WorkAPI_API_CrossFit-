from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class Atleta(Base):
    __tablename__ = "atletas"
    
    pk_id = Column(Integer, primary_key=True, index=True)
    id = Column(String(50), nullable=False)  # uuid
    nome = Column(String(50), nullable=False)
    cpf = Column(String(11), unique=True, nullable=False)
    idade = Column(Integer, nullable=False)
    peso = Column(Float(10, 2), nullable=False)
    altura = Column(Float(10, 2), nullable=False)
    sexo = Column(String(1), nullable=False)
    
    # Chaves estrangeiras
    centro_treinamento_id = Column(Integer, ForeignKey("centros_treinamento.pk_id"))
    categoria_id = Column(Integer, ForeignKey("categorias.pk_id"))
    
    # Relacionamentos
    categoria = relationship("Categoria", back_populates="atletas")
    centro_treinamento = relationship("CentroTreinamento", back_populates="atletas")

