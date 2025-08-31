from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
import uuid

from app.database.database import get_db
from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaCreate, CategoriaUpdate, CategoriaResponse

router = APIRouter(prefix="/categorias", tags=["categorias"])

@router.get("/", response_model=List[CategoriaResponse])
def get_categorias(db: Session = Depends(get_db)):
    """Listar todas as categorias"""
    categorias = db.query(Categoria).all()
    return categorias

@router.post("/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED)
def create_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    """Criar nova categoria"""
    try:
        # Gerar UUID para o campo id
        categoria_id = str(uuid.uuid4())
        
        db_categoria = Categoria(
            id=categoria_id,
            nome=categoria.nome
        )
        
        db.add(db_categoria)
        db.commit()
        db.refresh(db_categoria)
        
        return db_categoria
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe uma categoria cadastrada com o nome: {categoria.nome}"
        )

@router.get("/{categoria_id}", response_model=CategoriaResponse)
def get_categoria(categoria_id: int, db: Session = Depends(get_db)):
    """Buscar categoria por ID"""
    categoria = db.query(Categoria).filter(Categoria.pk_id == categoria_id).first()
    if not categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada"
        )
    return categoria

@router.put("/{categoria_id}", response_model=CategoriaResponse)
def update_categoria(categoria_id: int, categoria_update: CategoriaUpdate, db: Session = Depends(get_db)):
    """Atualizar categoria"""
    try:
        db_categoria = db.query(Categoria).filter(Categoria.pk_id == categoria_id).first()
        if not db_categoria:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Categoria não encontrada"
            )
        
        # Atualizar apenas os campos fornecidos
        update_data = categoria_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_categoria, field, value)
        
        db.commit()
        db.refresh(db_categoria)
        
        return db_categoria
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe uma categoria cadastrada com o nome: {categoria_update.nome}"
        )

@router.delete("/{categoria_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categoria(categoria_id: int, db: Session = Depends(get_db)):
    """Deletar categoria"""
    db_categoria = db.query(Categoria).filter(Categoria.pk_id == categoria_id).first()
    if not db_categoria:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Categoria não encontrada"
        )
    
    db.delete(db_categoria)
    db.commit()
    
    return None

