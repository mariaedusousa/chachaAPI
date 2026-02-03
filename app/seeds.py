import sys
sys.path.insert(0, '.')

from app.database.session import SessionLocal
from app.models.models import User, UserStats, Habit, HabitLog
from app.core.security import get_password_hash
from datetime import date

db = SessionLocal()

# Criar usuário
user = User(
    name="Maria",
    email="maria@email.com",
    password=get_password_hash("hash123")  # Usando hash para senha
)

db.add(user)
db.commit()
db.refresh(user)

# Criar estatísticas do usuário
user_stats = UserStats(
    user_id=user.id,
    total_points=120,
    level=2,
    streak=5
)

db.add(user_stats)

# Criar hábitos
habit1 = Habit(
    user_id=user.id,
    title="Beber água",
    description="Tomar 2L de água",
    frequency="daily",
    points=10
)

habit2 = Habit(
    user_id=user.id,
    title="Estudar",
    description="Estudar 1h",
    frequency="daily",
    points=20
)

db.add(habit1)
db.add(habit2)
db.commit()
db.refresh(habit1)
db.refresh(habit2)

# Criar logs de hábitos
log1 = HabitLog(
    habit_id=habit1.id,
    date=date.today(),
    completed=True
)

log2 = HabitLog(
    habit_id=habit2.id,
    date=date.today(),
    completed=False
)

db.add(log1)
db.add(log2)
db.commit()

print("Seeds criados com sucesso!")
