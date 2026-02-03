from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.models.models import UserStats
from app.schemas.schemas import UserStatsResponse
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/stats", tags=["stats"])


@router.get("/me", response_model=UserStatsResponse)
def get_my_stats(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtém estatísticas do usuário atual"""
    stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
    if not stats:
        raise HTTPException(status_code=404, detail="Estatísticas não encontradas")
    return stats


@router.get("/{user_id}", response_model=UserStatsResponse)
def get_user_stats(user_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtém estatísticas de um usuário (apenas para o próprio usuário por enquanto)"""
    if user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Acesso negado")
    
    stats = db.query(UserStats).filter(UserStats.user_id == user_id).first()
    if not stats:
        raise HTTPException(status_code=404, detail="Estatísticas não encontradas")
    return stats