from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import List
from app.database.session import get_db
from app.models.models import User, Habit, HabitLog, UserStats
from app.schemas.schemas import HabitLogCreate, HabitLogResponse, HabitLogUpdate
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/habits/{habit_id}/logs", tags=["habit_logs"])


@router.post("", response_model=HabitLogResponse, status_code=status.HTTP_201_CREATED)
async def create_habit_log(
    habit_id: int,
    log_data: HabitLogCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cria um novo log de hábito"""
    # Verifica se hábito pertence ao usuário
    habit = db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == current_user.id
    ).first()
    
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hábito não encontrado"
        )
    
    db_log = HabitLog(
        habit_id=habit_id,
        completed=log_data.completed,
        date=datetime.utcnow()
    )
    
    # Se completou o hábito, adiciona pontos às estatísticas
    if log_data.completed:
        stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if stats:
            stats.total_points += habit.points
            db.add(stats)
    
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log


@router.get("", response_model=List[HabitLogResponse])
async def list_habit_logs(
    habit_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lista logs de um hábito"""
    # Verifica se hábito pertence ao usuário
    habit = db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == current_user.id
    ).first()
    
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hábito não encontrado"
        )
    
    return db.query(HabitLog).filter(HabitLog.habit_id == habit_id).all()


@router.get("/{log_id}", response_model=HabitLogResponse)
async def get_habit_log(
    habit_id: int,
    log_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Obtém um log específico"""
    # Verifica se hábito pertence ao usuário
    habit = db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == current_user.id
    ).first()
    
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hábito não encontrado"
        )
    
    log = db.query(HabitLog).filter(
        HabitLog.id == log_id,
        HabitLog.habit_id == habit_id
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log não encontrado"
        )
    
    return log


@router.put("/{log_id}", response_model=HabitLogResponse)
async def update_habit_log(
    habit_id: int,
    log_id: int,
    log_update: HabitLogUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Atualiza um log de hábito"""
    # Verifica se hábito pertence ao usuário
    habit = db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == current_user.id
    ).first()
    
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hábito não encontrado"
        )
    
    log = db.query(HabitLog).filter(
        HabitLog.id == log_id,
        HabitLog.habit_id == habit_id
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log não encontrado"
        )
    
    # Atualiza apenas os campos fornecidos
    update_data = log_update.dict(exclude_unset=True)
    
    # Se muda para completed, adiciona pontos
    if "completed" in update_data and update_data["completed"] != log.completed:
        stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if stats:
            if update_data["completed"]:
                stats.total_points += habit.points
            else:
                stats.total_points = max(0, stats.total_points - habit.points)
            db.add(stats)
    
    for field, value in update_data.items():
        setattr(log, field, value)
    
    db.commit()
    db.refresh(log)
    return log


@router.delete("/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_habit_log(
    habit_id: int,
    log_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Deleta um log de hábito"""
    # Verifica se hábito pertence ao usuário
    habit = db.query(Habit).filter(
        Habit.id == habit_id,
        Habit.user_id == current_user.id
    ).first()
    
    if not habit:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Hábito não encontrado"
        )
    
    log = db.query(HabitLog).filter(
        HabitLog.id == log_id,
        HabitLog.habit_id == habit_id
    ).first()
    
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Log não encontrado"
        )
    
    # Se estava completo, remove pontos
    if log.completed:
        stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if stats:
            stats.total_points = max(0, stats.total_points - habit.points)
            db.add(stats)
    
    db.delete(log)
    db.commit()