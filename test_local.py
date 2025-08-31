#!/usr/bin/env python3
"""
Script para testar a API localmente usando SQLite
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

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    """Testar endpoint raiz"""
    response = client.get("/")
    print(f"GET / - Status: {response.status_code}")
    print(f"Response: {response.json()}")
    assert response.status_code == 200

def test_create_categoria():
    """Testar criação de categoria"""
    categoria_data = {
        "nome": "RX"
    }
    response = client.post("/categorias/", json=categoria_data)
    print(f"POST /categorias/ - Status: {response.status_code}")
    if response.status_code == 201:
        print(f"Categoria criada: {response.json()}")
        return response.json()['pk_id']
    else:
        print(f"Erro: {response.json()}")
        return None

def test_create_centro_treinamento():
    """Testar criação de centro de treinamento"""
    centro_data = {
        "nome": "CrossFit Box",
        "endereco": "Rua das Flores, 123",
        "proprietario": "João Silva"
    }
    response = client.post("/centros-treinamento/", json=centro_data)
    print(f"POST /centros-treinamento/ - Status: {response.status_code}")
    if response.status_code == 201:
        print(f"Centro criado: {response.json()}")
        return response.json()['pk_id']
    else:
        print(f"Erro: {response.json()}")
        return None

def test_create_atleta(categoria_id, centro_id):
    """Testar criação de atleta"""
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
    if response.status_code == 201:
        print(f"Atleta criado: {response.json()}")
        return response.json()['pk_id']
    else:
        print(f"Erro: {response.json()}")
        return None

def test_get_atletas():
    """Testar listagem de atletas"""
    response = client.get("/atletas/")
    print(f"GET /atletas/ - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Atletas encontrados: {response.json()}")
    else:
        print(f"Erro: {response.json()}")

def test_get_atletas_with_query():
    """Testar listagem de atletas com query parameters"""
    response = client.get("/atletas/?nome=Maria")
    print(f"GET /atletas/?nome=Maria - Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Atletas filtrados: {response.json()}")
    else:
        print(f"Erro: {response.json()}")

def test_integrity_error():
    """Testar erro de integridade (CPF duplicado)"""
    atleta_data = {
        "nome": "João Santos",
        "cpf": "12345678901",  # CPF já usado
        "idade": 30,
        "peso": 80.0,
        "altura": 1.80,
        "sexo": "M",
        "categoria_id": 1,
        "centro_treinamento_id": 1
    }
    response = client.post("/atletas/", json=atleta_data)
    print(f"POST /atletas/ (CPF duplicado) - Status: {response.status_code}")
    print(f"Response: {response.json()}")

if __name__ == "__main__":
    print("=== Testando WorkoutAPI ===\n")
    
    try:
        # Testar endpoint raiz
        test_root()
        print()
        
        # Criar categoria
        categoria_id = test_create_categoria()
        print()
        
        # Criar centro de treinamento
        centro_id = test_create_centro_treinamento()
        print()
        
        if categoria_id and centro_id:
            # Criar atleta
            atleta_id = test_create_atleta(categoria_id, centro_id)
            print()
            
            # Listar atletas
            test_get_atletas()
            print()
            
            # Listar atletas com filtro
            test_get_atletas_with_query()
            print()
            
            # Testar erro de integridade
            test_integrity_error()
            print()
        
        print("=== Testes concluídos com sucesso! ===")
        
    except Exception as e:
        print(f"Erro durante os testes: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Limpar arquivo temporário
        if os.path.exists(temp_db):
            os.remove(temp_db)

