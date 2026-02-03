from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # API
    API_TITLE: str = "Habits API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "API profissional para gerenciamento de hábitos"
    
    # Database
    DATABASE_URL: str
    DATABASE_TEST_URL: Optional[str] = None
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Retorna as configurações (cached)"""
    return Settings()