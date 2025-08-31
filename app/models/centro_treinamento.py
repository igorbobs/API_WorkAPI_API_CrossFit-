from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base

class CentroTreinamento(Base):
    __tablename__ = "centros_treinamento"
    
    pk_id = Column(Integer, primary_key=True, index=True)
    id = Column(String(50), nullable=False)  # uuid
    nome = Column(String(20), unique=True, nullable=False)
    endereco = Column(String(60), nullable=False)
    proprietario = Column(String(30), nullable=False)
    
    # Relacionamento com atletas
    atletas = relationship("Atleta", back_populates="centro_treinamento")

