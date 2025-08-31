from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base

class Categoria(Base):
    __tablename__ = "categorias"
    
    pk_id = Column(Integer, primary_key=True, index=True)
    id = Column(String(50), nullable=False)  # uuid
    nome = Column(String(10), unique=True, nullable=False)
    
    # Relacionamento com atletas
    atletas = relationship("Atleta", back_populates="categoria")

