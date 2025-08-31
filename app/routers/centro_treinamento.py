from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List
import uuid

from app.database.database import get_db
from app.models.centro_treinamento import CentroTreinamento
from app.schemas.centro_treinamento import CentroTreinamentoCreate, CentroTreinamentoUpdate, CentroTreinamentoResponse

router = APIRouter(prefix="/centros-treinamento", tags=["centros-treinamento"])

@router.get("/", response_model=List[CentroTreinamentoResponse])
def get_centros_treinamento(db: Session = Depends(get_db)):
    """Listar todos os centros de treinamento"""
    centros = db.query(CentroTreinamento).all()
    return centros

@router.post("/", response_model=CentroTreinamentoResponse, status_code=status.HTTP_201_CREATED)
def create_centro_treinamento(centro: CentroTreinamentoCreate, db: Session = Depends(get_db)):
    """Criar novo centro de treinamento"""
    try:
        # Gerar UUID para o campo id
        centro_id = str(uuid.uuid4())
        
        db_centro = CentroTreinamento(
            id=centro_id,
            nome=centro.nome,
            endereco=centro.endereco,
            proprietario=centro.proprietario
        )
        
        db.add(db_centro)
        db.commit()
        db.refresh(db_centro)
        
        return db_centro
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um centro de treinamento cadastrado com o nome: {centro.nome}"
        )

@router.get("/{centro_id}", response_model=CentroTreinamentoResponse)
def get_centro_treinamento(centro_id: int, db: Session = Depends(get_db)):
    """Buscar centro de treinamento por ID"""
    centro = db.query(CentroTreinamento).filter(CentroTreinamento.pk_id == centro_id).first()
    if not centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Centro de treinamento não encontrado"
        )
    return centro

@router.put("/{centro_id}", response_model=CentroTreinamentoResponse)
def update_centro_treinamento(centro_id: int, centro_update: CentroTreinamentoUpdate, db: Session = Depends(get_db)):
    """Atualizar centro de treinamento"""
    try:
        db_centro = db.query(CentroTreinamento).filter(CentroTreinamento.pk_id == centro_id).first()
        if not db_centro:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Centro de treinamento não encontrado"
            )
        
        # Atualizar apenas os campos fornecidos
        update_data = centro_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_centro, field, value)
        
        db.commit()
        db.refresh(db_centro)
        
        return db_centro
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um centro de treinamento cadastrado com o nome: {centro_update.nome}"
        )

@router.delete("/{centro_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_centro_treinamento(centro_id: int, db: Session = Depends(get_db)):
    """Deletar centro de treinamento"""
    db_centro = db.query(CentroTreinamento).filter(CentroTreinamento.pk_id == centro_id).first()
    if not db_centro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Centro de treinamento não encontrado"
        )
    
    db.delete(db_centro)
    db.commit()
    
    return None

