from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination

from app.database.database import engine, Base
from app.routers import atleta_router, categoria_router, centro_treinamento_router

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="WorkoutAPI",
    description="API de competição de CrossFit para gerenciar atletas, categorias e centros de treinamento",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(atleta_router)
app.include_router(categoria_router)
app.include_router(centro_treinamento_router)

# Adicionar paginação
add_pagination(app)

@app.get("/")
async def root():
    return {
        "message": "Bem-vindo à WorkoutAPI!",
        "description": "API de competição de CrossFit",
        "version": "1.0.0",
        "docs": "/docs"
    }

