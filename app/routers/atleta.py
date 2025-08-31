from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from fastapi_pagination import Page, paginate
from fastapi_pagination.ext.sqlalchemy import paginate as sqlalchemy_paginate
import uuid

from app.database.database import get_db
from app.models.atleta import Atleta
from app.models.categoria import Categoria
from app.models.centro_treinamento import CentroTreinamento
from app.schemas.atleta import AtletaCreate, AtletaUpdate, AtletaResponse, AtletaCustomResponse

router = APIRouter(prefix="/atletas", tags=["atletas"])

@router.get("/", response_model=Page[AtletaCustomResponse])
def get_atletas(
    nome: Optional[str] = Query(None, description="Filtrar por nome do atleta"),
    cpf: Optional[str] = Query(None, description="Filtrar por CPF do atleta"),
    db: Session = Depends(get_db)
):
    """
    Buscar atletas com query parameters opcionais para nome e CPF.
    Retorna response customizado com nome, centro_treinamento e categoria.
    Suporta paginação com limit e offset.
    """
    query = db.query(Atleta).join(CentroTreinamento).join(Categoria)
    
    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))
    
    if cpf:
        # Remove caracteres não numéricos do CPF para busca
        cpf_clean = ''.join(filter(str.isdigit, cpf))
        query = query.filter(Atleta.cpf == cpf_clean)
    
    atletas = query.all()
    
    # Criar response customizado
    result = []
    for atleta in atletas:
        result.append(AtletaCustomResponse(
            nome=atleta.nome,
            centro_treinamento=atleta.centro_treinamento.nome,
            categoria=atleta.categoria.nome
        ))
    
    # Aplicar paginação
    return paginate(result)

@router.post("/", response_model=AtletaResponse, status_code=status.HTTP_201_CREATED)
def create_atleta(atleta: AtletaCreate, db: Session = Depends(get_db)):
    """Criar novo atleta"""
    try:
        # Gerar UUID para o campo id
        atleta_id = str(uuid.uuid4())
        
        db_atleta = Atleta(
            id=atleta_id,
            nome=atleta.nome,
            cpf=atleta.cpf,
            idade=atleta.idade,
            peso=atleta.peso,
            altura=atleta.altura,
            sexo=atleta.sexo,
            categoria_id=atleta.categoria_id,
            centro_treinamento_id=atleta.centro_treinamento_id
        )
        
        db.add(db_atleta)
        db.commit()
        db.refresh(db_atleta)
        
        return db_atleta
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}"
        )

@router.get("/{atleta_id}", response_model=AtletaResponse)
def get_atleta(atleta_id: int, db: Session = Depends(get_db)):
    """Buscar atleta por ID"""
    atleta = db.query(Atleta).filter(Atleta.pk_id == atleta_id).first()
    if not atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Atleta não encontrado"
        )
    return atleta

@router.put("/{atleta_id}", response_model=AtletaResponse)
def update_atleta(atleta_id: int, atleta_update: AtletaUpdate, db: Session = Depends(get_db)):
    """Atualizar atleta"""
    try:
        db_atleta = db.query(Atleta).filter(Atleta.pk_id == atleta_id).first()
        if not db_atleta:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Atleta não encontrado"
            )
        
        # Atualizar apenas os campos fornecidos
        update_data = atleta_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_atleta, field, value)
        
        db.commit()
        db.refresh(db_atleta)
        
        return db_atleta
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta_update.cpf}"
        )

@router.delete("/{atleta_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_atleta(atleta_id: int, db: Session = Depends(get_db)):
    """Deletar atleta"""
    db_atleta = db.query(Atleta).filter(Atleta.pk_id == atleta_id).first()
    if not db_atleta:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Atleta não encontrado"
        )
    
    db.delete(db_atleta)
    db.commit()
    
    return None

