#!/usr/bin/env bash
# Quick Reference Card - Habits API

cat << 'EOF'

╔═══════════════════════════════════════════════════════════════╗
║          HABITS API - QUICK REFERENCE CARD                   ║
╚═══════════════════════════════════════════════════════════════╝

📍 LOCALIZAÇÃO
──────────────────────────────────────────────────────────────
API:              http://localhost:8000
Documentação:     http://localhost:8000/docs
ReDoc:            http://localhost:8000/redoc
Health Check:     http://localhost:8000/health

🚀 COMANDOS INICIAIS
──────────────────────────────────────────────────────────────
# Windows
start.bat

# Linux/macOS
./start.sh

# Docker Compose (manual)
docker-compose up -d

🛑 PARAR A APLICAÇÃO
──────────────────────────────────────────────────────────────
docker-compose down

📝 REGISTRAR USUÁRIO
──────────────────────────────────────────────────────────────
POST /users/register
{
  "name": "João Silva",
  "email": "joao@example.com",
  "password": "senhaSegura123"
}

🔐 FAZER LOGIN
──────────────────────────────────────────────────────────────
POST /users/login
{
  "email": "joao@example.com",
  "password": "senhaSegura123"
}
Response: { "access_token": "...", "token_type": "bearer" }

✏️ CRIAR HÁBITO
──────────────────────────────────────────────────────────────
POST /habits
Authorization: Bearer {token}
{
  "title": "Exercício",
  "description": "30 min corrida",
  "frequency": "daily",
  "points": 10,
  "active": true
}

📊 MARCAR COMPLETO
──────────────────────────────────────────────────────────────
POST /habits/{habit_id}/logs
Authorization: Bearer {token}
{ "completed": true }

📈 VER ESTATÍSTICAS
──────────────────────────────────────────────────────────────
GET /stats/me
Authorization: Bearer {token}

📚 LISTAR HÁBITOS
──────────────────────────────────────────────────────────────
GET /habits
Authorization: Bearer {token}

🔍 BUSCAR HÁBITO ESPECÍFICO
──────────────────────────────────────────────────────────────
GET /habits/{habit_id}
Authorization: Bearer {token}

✎ ATUALIZAR HÁBITO
──────────────────────────────────────────────────────────────
PUT /habits/{habit_id}
Authorization: Bearer {token}
{ "title": "Novo título", "active": true }

🗑️ DELETAR HÁBITO
──────────────────────────────────────────────────────────────
DELETE /habits/{habit_id}
Authorization: Bearer {token}

🧪 TESTES
──────────────────────────────────────────────────────────────
# Executar todos
docker-compose exec api pytest

# Com cobertura
docker-compose exec api pytest --cov=app

# Teste específico
docker-compose exec api pytest tests/test_main.py::test_register_user

📋 LOGS
──────────────────────────────────────────────────────────────
# API logs
docker-compose logs -f api

# Database logs
docker-compose logs -f db

# Filtrar erros
docker-compose logs api | grep ERROR

🔧 SHELL
──────────────────────────────────────────────────────────────
# Terminal da API
docker-compose exec api bash

# Terminal do PostgreSQL
docker-compose exec db psql -U user -d habits_db

🗄️ BANCO DE DADOS
──────────────────────────────────────────────────────────────
Host:     localhost
Port:     5432
User:     user (padrão)
Password: password (padrão)
Database: habits_db
Arquivo:  .env

🛠️ MAKE COMMANDS (Linux/macOS)
──────────────────────────────────────────────────────────────
make up              - Iniciar
make down            - Parar
make logs            - Ver logs da API
make logs-db         - Ver logs do BD
make test            - Executar testes
make test-cov        - Testes com cobertura
make shell           - Terminal da API
make db-shell        - Terminal PostgreSQL
make restart         - Reiniciar tudo
make restart-db      - Reiniciar BD
make clean           - Limpar e remover

🔐 FREQUÊNCIAS SUPORTADAS
──────────────────────────────────────────────────────────────
daily               - Todos os dias
weekly              - Semanalmente
monthly             - Mensalmente
yearly              - Anualmente
custom              - Personalizado

📊 ESTRUTURA DE DADOS
──────────────────────────────────────────────────────────────
User:
  - id (int)
  - name (string)
  - email (string unique)
  - password (hashed)
  - created_at (datetime)

Habit:
  - id (int)
  - user_id (FK)
  - title (string)
  - description (string)
  - frequency (string)
  - points (int 1-1000)
  - active (boolean)
  - created_at (datetime)

HabitLog:
  - id (int)
  - habit_id (FK)
  - date (datetime)
  - completed (boolean)

UserStats:
  - id (int)
  - user_id (FK unique)
  - total_points (int)
  - level (int)
  - streak (int)

🌐 HEADERS OBRIGATÓRIOS
──────────────────────────────────────────────────────────────
Content-Type: application/json

Para rotas protegidas:
Authorization: Bearer {seu_token_jwt}

📞 CÓDIGOS HTTP
──────────────────────────────────────────────────────────────
200 - OK
201 - Created
204 - No Content (sucesso sem retorno)
400 - Bad Request
401 - Unauthorized
404 - Not Found
500 - Internal Server Error

🚨 COMMON ERRORS
──────────────────────────────────────────────────────────────
401 Unauthorized
  → Token inválido ou expirado
  → Faça login novamente

400 Bad Request
  → Dados inválidos no corpo da requisição
  → Verifique formato JSON

404 Not Found
  → Recurso não existe
  → Verifique se ID está correto

🔄 AMBIENTE DE VARIÁVEIS
──────────────────────────────────────────────────────────────
DATABASE_URL=postgresql://user:password@db:5432/habits_db
SECRET_KEY=sua-chave-secreta-aqui
ENVIRONMENT=development
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

📚 DOCUMENTAÇÃO
──────────────────────────────────────────────────────────────
README.md          - Visão geral
SETUP.md           - Guia de setup
DOCS.md            - API completa
DEPLOYMENT.md      - Deploy
PROJECT_SUMMARY.md - Resumo do projeto

✨ EXTRA
──────────────────────────────────────────────────────────────
# Gerar SECRET_KEY
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

# Verificar integridade
python3 check_setup.py

# Ver status
curl http://localhost:8000/health

╔═══════════════════════════════════════════════════════════════╗
║  Para mais informações, consulte os arquivos .md            ║
║  ou acesse http://localhost:8000/docs                       ║
╚═══════════════════════════════════════════════════════════════╝

EOF