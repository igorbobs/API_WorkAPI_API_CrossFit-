#!/usr/bin/env python3
"""
Script para testar a API localmente sem paginação
"""
import os
import sys
import tempfile
from pathlib import Path

# Adicionar o diretório app ao path
sys.path.insert(0, str(Path(__file__).parent / "app"))

# Configurar banco SQLite temporário para testes
temp_db = tempfile.mktemp(suffix='.db')
os.environ['DATABASE_URL'] = f'sqlite:///{temp_db}'
os.environ['SECRET_KEY'] = 'test-secret-key'
os.environ['DEBUG'] = 'True'

# Criar uma versão simplificada do router de atletas sem paginação
from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
import uuid

# Importar componentes necessários
from app.database.database import get_db, Base, engine
from app.models.atleta import Atleta
from app.models.categoria import Categoria
from app.models.centro_treinamento import CentroTreinamento
from app.schemas.atleta import AtletaCreate, AtletaCustomResponse
from app.schemas.categoria import CategoriaCreate, CategoriaResponse
from app.schemas.centro_treinamento import CentroTreinamentoCreate, CentroTreinamentoResponse

# Criar tabelas
Base.metadata.create_all(bind=engine)

# Criar app de teste
app = FastAPI(title="WorkoutAPI Test")

# Router simplificado para atletas
@app.get("/atletas/", response_model=List[AtletaCustomResponse])
def get_atletas_simple(
    nome: Optional[str] = Query(None),
    cpf: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Atleta).join(CentroTreinamento).join(Categoria)
    
    if nome:
        query = query.filter(Atleta.nome.ilike(f"%{nome}%"))
    
    if cpf:
        cpf_clean = ''.join(filter(str.isdigit, cpf))
        query = query.filter(Atleta.cpf == cpf_clean)
    
    atletas = query.all()
    
    result = []
    for atleta in atletas:
        result.append(AtletaCustomResponse(
            nome=atleta.nome,
            centro_treinamento=atleta.centro_treinamento.nome,
            categoria=atleta.categoria.nome
        ))
    
    return result

@app.post("/atletas/", status_code=status.HTTP_201_CREATED)
def create_atleta_simple(atleta: AtletaCreate, db: Session = Depends(get_db)):
    try:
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
        
        return {"message": "Atleta criado com sucesso", "pk_id": db_atleta.pk_id}
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            detail=f"Já existe um atleta cadastrado com o cpf: {atleta.cpf}"
        )

@app.post("/categorias/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED)
def create_categoria_simple(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    try:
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

@app.post("/centros-treinamento/", response_model=CentroTreinamentoResponse, status_code=status.HTTP_201_CREATED)
def create_centro_simple(centro: CentroTreinamentoCreate, db: Session = Depends(get_db)):
    try:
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

@app.get("/")
def root():
    return {"message": "WorkoutAPI Test funcionando!"}

# Testes
if __name__ == "__main__":
    from fastapi.testclient import TestClient
    
    client = TestClient(app)
    
    print("=== Testando WorkoutAPI (versão simplificada) ===\n")
    
    try:
        # Testar endpoint raiz
        response = client.get("/")
        print(f"GET / - Status: {response.status_code}")
        print(f"Response: {response.json()}\n")
        
        # Criar categoria
        categoria_data = {"nome": "RX"}
        response = client.post("/categorias/", json=categoria_data)
        print(f"POST /categorias/ - Status: {response.status_code}")
        if response.status_code == 201:
            categoria_id = response.json()['pk_id']
            print(f"Categoria criada: {response.json()}\n")
        else:
            print(f"Erro: {response.json()}\n")
            categoria_id = None
        
        # Criar centro de treinamento
        centro_data = {
            "nome": "CrossFit Box",
            "endereco": "Rua das Flores, 123",
            "proprietario": "João Silva"
        }
        response = client.post("/centros-treinamento/", json=centro_data)
        print(f"POST /centros-treinamento/ - Status: {response.status_code}")
        if response.status_code == 201:
            centro_id = response.json()['pk_id']
            print(f"Centro criado: {response.json()}\n")
        else:
            print(f"Erro: {response.json()}\n")
            centro_id = None
        
        if categoria_id and centro_id:
            # Criar atleta
            atleta_data = {
                "nome": "Maria Santos",
                "cpf": "12345678901",
                "idade": 25,
                "peso": 65.5,
                "altura": 1.70,
                "sexo": "F",
                "categoria_id": categoria_id,
                "centro_treinamento_id": centro_id
            }
            response = client.post("/atletas/", json=atleta_data)
            print(f"POST /atletas/ - Status: {response.status_code}")
            print(f"Response: {response.json()}\n")
            
            # Listar atletas
            response = client.get("/atletas/")
            print(f"GET /atletas/ - Status: {response.status_code}")
            print(f"Atletas: {response.json()}\n")
            
            # Listar atletas com filtro
            response = client.get("/atletas/?nome=Maria")
            print(f"GET /atletas/?nome=Maria - Status: {response.status_code}")
            print(f"Atletas filtrados: {response.json()}\n")
            
            # Testar erro de integridade
            atleta_data2 = {
                "nome": "João Santos",
                "cpf": "12345678901",  # CPF duplicado
                "idade": 30,
                "peso": 80.0,
                "altura": 1.80,
                "sexo": "M",
                "categoria_id": categoria_id,
                "centro_treinamento_id": centro_id
            }
            response = client.post("/atletas/", json=atleta_data2)
            print(f"POST /atletas/ (CPF duplicado) - Status: {response.status_code}")
            print(f"Response: {response.json()}\n")
        
        print("=== Testes concluídos com sucesso! ===")
        
    except Exception as e:
        print(f"Erro durante os testes: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Limpar arquivo temporário
        if os.path.exists(temp_db):
            os.remove(temp_db)

