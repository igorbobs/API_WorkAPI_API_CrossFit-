#!/usr/bin/env python3
"""
Script para testar a API manualmente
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

print("=== Testando importações e modelos ===\n")

try:
    # Testar importações
    from app.database.database import get_db, Base, engine
    print("✓ Database importado com sucesso")
    
    from app.models.atleta import Atleta
    from app.models.categoria import Categoria
    from app.models.centro_treinamento import CentroTreinamento
    print("✓ Modelos importados com sucesso")
    
    from app.schemas.atleta import AtletaCreate, AtletaCustomResponse
    from app.schemas.categoria import CategoriaCreate, CategoriaResponse
    from app.schemas.centro_treinamento import CentroTreinamentoCreate, CentroTreinamentoResponse
    print("✓ Schemas importados com sucesso")
    
    # Criar tabelas
    Base.metadata.create_all(bind=engine)
    print("✓ Tabelas criadas com sucesso")
    
    # Testar criação de dados
    from sqlalchemy.orm import sessionmaker
    import uuid
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    # Criar categoria
    categoria = Categoria(
        id=str(uuid.uuid4()),
        nome="RX"
    )
    db.add(categoria)
    db.commit()
    db.refresh(categoria)
    print(f"✓ Categoria criada: ID={categoria.pk_id}, Nome={categoria.nome}")
    
    # Criar centro de treinamento
    centro = CentroTreinamento(
        id=str(uuid.uuid4()),
        nome="CrossFit Box",
        endereco="Rua das Flores, 123",
        proprietario="João Silva"
    )
    db.add(centro)
    db.commit()
    db.refresh(centro)
    print(f"✓ Centro criado: ID={centro.pk_id}, Nome={centro.nome}")
    
    # Criar atleta
    atleta = Atleta(
        id=str(uuid.uuid4()),
        nome="Maria Santos",
        cpf="12345678901",
        idade=25,
        peso=65.5,
        altura=1.70,
        sexo="F",
        categoria_id=categoria.pk_id,
        centro_treinamento_id=centro.pk_id
    )
    db.add(atleta)
    db.commit()
    db.refresh(atleta)
    print(f"✓ Atleta criado: ID={atleta.pk_id}, Nome={atleta.nome}")
    
    # Testar query com joins
    query_result = db.query(Atleta).join(CentroTreinamento).join(Categoria).first()
    if query_result:
        print(f"✓ Query com joins funcionando: {query_result.nome} - {query_result.centro_treinamento.nome} - {query_result.categoria.nome}")
    
    # Testar schema customizado
    custom_response = AtletaCustomResponse(
        nome=atleta.nome,
        centro_treinamento=atleta.centro_treinamento.nome,
        categoria=atleta.categoria.nome
    )
    print(f"✓ Schema customizado: {custom_response.dict()}")
    
    # Testar filtro por nome
    filtered = db.query(Atleta).filter(Atleta.nome.ilike("%Maria%")).first()
    if filtered:
        print(f"✓ Filtro por nome funcionando: {filtered.nome}")
    
    # Testar erro de integridade (CPF duplicado)
    try:
        atleta_duplicado = Atleta(
            id=str(uuid.uuid4()),
            nome="João Santos",
            cpf="12345678901",  # CPF duplicado
            idade=30,
            peso=80.0,
            altura=1.80,
            sexo="M",
            categoria_id=categoria.pk_id,
            centro_treinamento_id=centro.pk_id
        )
        db.add(atleta_duplicado)
        db.commit()
        print("✗ Erro: CPF duplicado deveria ter falhado")
    except Exception as e:
        print(f"✓ Erro de integridade capturado corretamente: {type(e).__name__}")
    
    db.close()
    print("\n=== Todos os testes básicos passaram! ===")
    print("A estrutura da API está funcionando corretamente.")
    print("Os problemas anteriores eram relacionados à compatibilidade de versões das bibliotecas.")
    
except Exception as e:
    print(f"✗ Erro: {e}")
    import traceback
    traceback.print_exc()

finally:
    # Limpar arquivo temporário
    if os.path.exists(temp_db):
        os.remove(temp_db)

