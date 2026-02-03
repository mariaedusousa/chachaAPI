#!/bin/bash
# Script para inicializar o banco de dados

set -e

echo "Aguardando banco de dados ficar disponível..."
python -c "
import psycopg2
import time
import os

db_url = os.getenv('DATABASE_URL', 'postgresql://user:password@db:5432/habits_db')

for i in range(30):
    try:
        conn = psycopg2.connect(db_url)
        conn.close()
        print('Banco de dados está disponível!')
        break
    except Exception as e:
        print(f'Tentativa {i+1}: {str(e)}')
        time.sleep(1)
else:
    print('Banco de dados não ficou disponível a tempo')
    exit(1)
"

echo "Criando tabelas..."
python -c "
from app.database.session import engine, Base
from app.models.models import *

Base.metadata.create_all(bind=engine)
print('Tabelas criadas com sucesso!')
"

echo "Banco de dados inicializado!"