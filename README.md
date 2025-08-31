# WorkoutAPI - API de Competição de CrossFit

Uma API robusta desenvolvida com FastAPI para gerenciar competições de CrossFit, incluindo atletas, centros de treinamento e categorias.

## 🚀 Funcionalidades Implementadas

### ✅ Query Parameters
- Endpoint `GET /atletas/` com filtros por **nome** e **cpf**
- Busca flexível com suporte a filtros combinados

### ✅ Response Customizado
- Endpoint `GET /atletas/` retorna response otimizado contendo apenas:
  - **nome** do atleta
  - **centro_treinamento** (nome)
  - **categoria** (nome)

### ✅ Tratamento de Exceções
- **IntegrityError** capturado e tratado adequadamente
- Retorna status code **303** conforme especificado
- Mensagem personalizada: *"Já existe um atleta cadastrado com o cpf: x"*

### ✅ Paginação com fastapi-pagination
- Implementação completa de paginação usando **fastapi-pagination**
- Suporte a parâmetros **limit** e **offset**
- Paginação automática em todos os endpoints de listagem

### ✅ Containerização com Docker
- **Dockerfile** otimizado para produção
- **docker-compose.yml** com PostgreSQL
- Configuração completa de ambiente

## 🏗️ Arquitetura

```
workout_api/
├── app/
│   ├── core/           # Configurações centrais
│   ├── database/       # Configuração do banco
│   ├── models/         # Modelos SQLAlchemy
│   ├── schemas/        # Schemas Pydantic
│   ├── routers/        # Endpoints da API
│   └── main.py         # Aplicação principal
├── tests/              # Testes automatizados
├── docker/             # Arquivos Docker
├── requirements.txt    # Dependências Python
├── docker-compose.yml  # Orquestração de containers
├── Dockerfile         # Imagem da aplicação
└── INSTRUCOES.md      # Guia de uso detalhado
```

## 📊 Modelos de Dados

### Atleta
- **pk_id** (PK) - Integer
- **id** - String(50) - UUID
- **nome** - String(50)
- **cpf** - String(11) - Unique
- **idade** - Integer
- **peso** - Float(10,2)
- **altura** - Float(10,2)
- **sexo** - String(1)
- **centro_treinamento_id** (FK)
- **categoria_id** (FK)

### Categoria
- **pk_id** (PK) - Integer
- **id** - String(50) - UUID
- **nome** - String(10) - Unique

### Centro de Treinamento
- **pk_id** (PK) - Integer
- **id** - String(50) - UUID
- **nome** - String(20) - Unique
- **endereco** - String(60)
- **proprietario** - String(30)

## 🔧 Tecnologias

- **FastAPI** 0.104.1 - Framework web moderno e rápido
- **SQLAlchemy** 2.0.21 - ORM para Python
- **Pydantic** - Validação de dados
- **fastapi-pagination** 0.12.0 - Paginação automática
- **PostgreSQL** - Banco de dados principal
- **Docker** - Containerização
- **Uvicorn** - Servidor ASGI

## 🚀 Como Usar

### Execução com Docker (Recomendado)
```bash
docker-compose up --build
```

### Execução Local
```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Acessar a API
- **API:** http://localhost:8000
- **Documentação:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📋 Endpoints Principais

### Atletas
- `GET /atletas/` - Listar com filtros (nome, cpf) e paginação
- `POST /atletas/` - Criar novo atleta
- `GET /atletas/{id}` - Buscar por ID
- `PUT /atletas/{id}` - Atualizar
- `DELETE /atletas/{id}` - Deletar

### Categorias
- `GET /categorias/` - Listar todas
- `POST /categorias/` - Criar nova
- `GET /categorias/{id}` - Buscar por ID
- `PUT /categorias/{id}` - Atualizar
- `DELETE /categorias/{id}` - Deletar

### Centros de Treinamento
- `GET /centros-treinamento/` - Listar todos
- `POST /centros-treinamento/` - Criar novo
- `GET /centros-treinamento/{id}` - Buscar por ID
- `PUT /centros-treinamento/{id}` - Atualizar
- `DELETE /centros-treinamento/{id}` - Deletar

## 🧪 Testes

Execute os testes incluídos:
```bash
python test_manual.py
```

## 📖 Documentação Detalhada

Consulte o arquivo [INSTRUCOES.md](INSTRUCOES.md) para:
- Guia completo de instalação
- Exemplos de uso com curl
- Estrutura detalhada do banco
- Configurações avançadas

## 🎯 Requisitos Atendidos

- ✅ **Query parameters** nos endpoints (nome, cpf)
- ✅ **Response customizado** no GET all atletas
- ✅ **Tratamento de IntegrityError** com status 303
- ✅ **Paginação** com fastapi-pagination (limit e offset)
- ✅ **Containerização** completa com Docker
- ✅ **Arquitetura modular** e escalável
- ✅ **Documentação automática** com Swagger
- ✅ **CORS** configurado para desenvolvimento
- ✅ **Validações** robustas com Pydantic

---

**Desenvolvido com ❤️ usando FastAPI e Python**

