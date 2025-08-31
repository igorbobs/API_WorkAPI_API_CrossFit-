# WorkoutAPI - Instruções de Uso

## Como Executar o Projeto

### Opção 1: Usando Docker (Recomendado)

1. **Certifique-se de ter Docker e Docker Compose instalados**

2. **Clone ou baixe o projeto**

3. **Execute com Docker Compose:**
   ```bash
   cd workout_api
   docker-compose up --build
   ```

4. **A API estará disponível em:** `http://localhost:8000`

5. **Documentação automática:** `http://localhost:8000/docs`

### Opção 2: Execução Local

1. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure as variáveis de ambiente:**
   ```bash
   export DATABASE_URL="sqlite:///./workout.db"
   export SECRET_KEY="your-secret-key"
   export DEBUG="True"
   ```

3. **Execute a aplicação:**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

## Funcionalidades Implementadas

### ✅ Query Parameters
- **GET /atletas/** suporta filtros por `nome` e `cpf`
- Exemplo: `GET /atletas/?nome=Maria&cpf=12345678901`

### ✅ Response Customizado
- **GET /atletas/** retorna apenas:
  - nome
  - centro_treinamento
  - categoria

### ✅ Tratamento de Exceções
- **IntegrityError** retorna status `303` com mensagem personalizada
- Exemplo: "Já existe um atleta cadastrado com o cpf: 12345678901"

### ✅ Paginação
- Todos os endpoints de listagem suportam paginação
- Parâmetros automáticos: `page`, `size`
- Exemplo: `GET /atletas/?page=1&size=10`

## Endpoints Disponíveis

### Atletas
- `GET /atletas/` - Listar atletas (com filtros e paginação)
- `POST /atletas/` - Criar atleta
- `GET /atletas/{id}` - Buscar atleta por ID
- `PUT /atletas/{id}` - Atualizar atleta
- `DELETE /atletas/{id}` - Deletar atleta

### Categorias
- `GET /categorias/` - Listar categorias
- `POST /categorias/` - Criar categoria
- `GET /categorias/{id}` - Buscar categoria por ID
- `PUT /categorias/{id}` - Atualizar categoria
- `DELETE /categorias/{id}` - Deletar categoria

### Centros de Treinamento
- `GET /centros-treinamento/` - Listar centros
- `POST /centros-treinamento/` - Criar centro
- `GET /centros-treinamento/{id}` - Buscar centro por ID
- `PUT /centros-treinamento/{id}` - Atualizar centro
- `DELETE /centros-treinamento/{id}` - Deletar centro

## Exemplos de Uso

### Criar Categoria
```bash
curl -X POST "http://localhost:8000/categorias/" \
     -H "Content-Type: application/json" \
     -d '{"nome": "RX"}'
```

### Criar Centro de Treinamento
```bash
curl -X POST "http://localhost:8000/centros-treinamento/" \
     -H "Content-Type: application/json" \
     -d '{
       "nome": "CrossFit Box",
       "endereco": "Rua das Flores, 123",
       "proprietario": "João Silva"
     }'
```

### Criar Atleta
```bash
curl -X POST "http://localhost:8000/atletas/" \
     -H "Content-Type: application/json" \
     -d '{
       "nome": "Maria Santos",
       "cpf": "12345678901",
       "idade": 25,
       "peso": 65.5,
       "altura": 1.70,
       "sexo": "F",
       "categoria_id": 1,
       "centro_treinamento_id": 1
     }'
```

### Listar Atletas com Filtros
```bash
# Todos os atletas
curl "http://localhost:8000/atletas/"

# Filtrar por nome
curl "http://localhost:8000/atletas/?nome=Maria"

# Filtrar por CPF
curl "http://localhost:8000/atletas/?cpf=12345678901"

# Com paginação
curl "http://localhost:8000/atletas/?page=1&size=5"
```

## Estrutura do Banco de Dados

### Tabela: atletas
- `pk_id` (PK) - Integer
- `id` - String(50) - UUID
- `nome` - String(50)
- `cpf` - String(11) - Unique
- `idade` - Integer
- `peso` - Float(10,2)
- `altura` - Float(10,2)
- `sexo` - String(1)
- `centro_treinamento_id` (FK) - Integer
- `categoria_id` (FK) - Integer

### Tabela: categorias
- `pk_id` (PK) - Integer
- `id` - String(50) - UUID
- `nome` - String(10) - Unique

### Tabela: centros_treinamento
- `pk_id` (PK) - Integer
- `id` - String(50) - UUID
- `nome` - String(20) - Unique
- `endereco` - String(60)
- `proprietario` - String(30)

## Observações Importantes

1. **Validações:**
   - CPF deve ter 11 dígitos
   - Sexo deve ser 'M' ou 'F'
   - Todos os campos obrigatórios devem ser preenchidos

2. **Tratamento de Erros:**
   - CPF duplicado retorna status 303
   - Dados inválidos retornam status 422
   - Recurso não encontrado retorna status 404

3. **CORS:**
   - Configurado para aceitar requisições de qualquer origem
   - Adequado para desenvolvimento e testes

4. **Documentação:**
   - Swagger UI disponível em `/docs`
   - ReDoc disponível em `/redoc`

## Testes

Execute os testes incluídos:
```bash
python test_manual.py
```

Este script testa:
- Criação de modelos
- Relacionamentos entre tabelas
- Validações
- Tratamento de exceções
- Queries com filtros

