from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.database.session import engine, Base
from app.routes import users, habits, habit_logs, stats

# Configurações
settings = get_settings()

# Cria as tabelas
Base.metadata.create_all(bind=engine)

# Inicializa a aplicação
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar domínios
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(users)
app.include_router(habits)
app.include_router(habit_logs)
app.include_router(stats)


@app.get("/health", tags=["health"])
async def health_check():
    """Health check da API"""
    return {
        "status": "healthy",
        "version": settings.API_VERSION,
        "environment": settings.ENVIRONMENT
    }


@app.get("/", tags=["root"])
async def root():
    """Endpoint raiz"""
    return {
        "message": f"Bem-vindo à {settings.API_TITLE}",
        "version": settings.API_VERSION,
        "docs": "/docs"
    }