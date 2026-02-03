from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import date
from app.database.session import get_db
from app.models.models import Habit, HabitLog, UserStats
from app.schemas.schemas import HabitLogCreate, HabitLogResponse, HabitLogUpdate
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/habits/{habit_id}/logs", tags=["habit_logs"])


@router.post("", response_model=HabitLogResponse, status_code=status.HTTP_201_CREATED)
def create_habit_log(habit_id: int, log: HabitLogCreate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Cria um log para um hábito"""
    # Verifica se o hábito existe e pertence ao usuário
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    # Verifica se já existe um log para essa data
    existing_log = db.query(HabitLog).filter(HabitLog.habit_id == habit_id, HabitLog.date == log.date).first()
    if existing_log:
        raise HTTPException(status_code=400, detail="Já existe um log para essa data")
    
    db_log = HabitLog(
        habit_id=habit_id,
        date=log.date,
        completed=log.completed
    )
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    
    # Atualiza estatísticas se o hábito foi completado
    if log.completed:
        user_stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if user_stats:
            user_stats.total_points += habit.points
            # Lógica simples para level e streak pode ser adicionada aqui
            db.commit()
    
    return db_log


@router.get("", response_model=List[HabitLogResponse])
def get_habit_logs(habit_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Lista logs de um hábito"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    logs = db.query(HabitLog).filter(HabitLog.habit_id == habit_id).all()
    return logs


@router.get("/{log_id}", response_model=HabitLogResponse)
def get_habit_log(habit_id: int, log_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtém um log específico"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    log = db.query(HabitLog).filter(HabitLog.id == log_id, HabitLog.habit_id == habit_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log não encontrado")
    
    return log


@router.put("/{log_id}", response_model=HabitLogResponse)
def update_habit_log(habit_id: int, log_id: int, log_update: HabitLogUpdate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Atualiza um log"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    log = db.query(HabitLog).filter(HabitLog.id == log_id, HabitLog.habit_id == habit_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log não encontrado")
    
    old_completed = log.completed
    for field, value in log_update.dict(exclude_unset=True).items():
        setattr(log, field, value)
    
    # Atualiza estatísticas se o status mudou
    if log.completed != old_completed:
        user_stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if user_stats:
            if log.completed:
                user_stats.total_points += habit.points
            else:
                user_stats.total_points -= habit.points
            db.commit()
    
    db.commit()
    db.refresh(log)
    return log


@router.delete("/{log_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_habit_log(habit_id: int, log_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Deleta um log"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    log = db.query(HabitLog).filter(HabitLog.id == log_id, HabitLog.habit_id == habit_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Log não encontrado")
    
    # Reverte pontos se o log estava completado
    if log.completed:
        user_stats = db.query(UserStats).filter(UserStats.user_id == current_user.id).first()
        if user_stats:
            user_stats.total_points -= habit.points
            db.commit()
    
    db.delete(log)
    db.commit()
    return