from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.database.session import get_db
from app.models.models import Habit, HabitLog
from app.schemas.schemas import HabitCreate, HabitResponse, HabitUpdate, HabitWithLogs, HabitLogResponse
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/habits", tags=["habits"])


@router.post("", response_model=HabitResponse, status_code=status.HTTP_201_CREATED)
def create_habit(habit: HabitCreate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Cria um novo hábito"""
    db_habit = Habit(
        user_id=current_user.id,
        title=habit.title,
        description=habit.description,
        frequency=habit.frequency,
        points=habit.points
    )
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit


@router.get("", response_model=List[HabitResponse])
def get_habits(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Lista hábitos do usuário"""
    habits = db.query(Habit).filter(Habit.user_id == current_user.id).offset(skip).limit(limit).all()
    return habits


@router.get("/{habit_id}", response_model=HabitWithLogs)
def get_habit(habit_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Obtém um hábito com seus logs"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    logs = db.query(HabitLog).filter(HabitLog.habit_id == habit_id).all()
    return {
        "id": habit.id,
        "user_id": habit.user_id,
        "title": habit.title,
        "description": habit.description,
        "frequency": habit.frequency,
        "points": habit.points,
        "active": habit.active,
        "created_at": habit.created_at,
        "logs": logs
    }


@router.put("/{habit_id}", response_model=HabitResponse)
def update_habit(habit_id: int, habit_update: HabitUpdate, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Atualiza um hábito"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    for field, value in habit_update.dict(exclude_unset=True).items():
        setattr(habit, field, value)
    
    db.commit()
    db.refresh(habit)
    return habit


@router.delete("/{habit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_habit(habit_id: int, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    """Deleta um hábito"""
    habit = db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == current_user.id).first()
    if not habit:
        raise HTTPException(status_code=404, detail="Hábito não encontrado")
    
    db.delete(habit)
    db.commit()
    return