# Habits API - Documentação Completa

Uma API profissional desenvolvida com FastAPI para gerenciamento de hábitos, com autenticação JWT, banco de dados PostgreSQL e containerização Docker.

---

## 📑 Índice

1. [Visão Geral](#visão-geral)
2. [Instalação e Execução](#instalação-e-execução)
3. [Documentação da API](#documentação-da-api)
4. [Deployment](#deployment)
5. [Estrutura do Projeto](#estrutura-do-projeto)
6. [Segurança](#segurança)
7. [Troubleshooting](#troubleshooting)

---

## Visão Geral

### Características

✨ **Funcionalidades Principais:**
- ✅ Autenticação e autorização com JWT
- ✅ Gerenciamento completo de usuários (CRUD)
- ✅ Criação e rastreamento de hábitos
- ✅ Log de conclusão de hábitos com sistema de pontos
- ✅ Estatísticas de usuários (pontos, nível, streak)
- ✅ API RESTful com documentação automática (Swagger)
- ✅ Validação de dados com Pydantic
- ✅ Containerização com Docker e Docker Compose
- ✅ Testes unitários com pytest

### Arquitetura

```
api/
├── app/
│   ├── core/                 # Configurações e segurança
│   │   ├── config.py        # Configurações da aplicação
│   │   └── security.py      # JWT e hashing de senhas
│   ├── database/            # Camada de banco de dados
│   │   └── session.py       # Configuração SQLAlchemy
│   ├── models/              # Modelos SQLAlchemy
│   │   └── models.py        # User, Habit, HabitLog, UserStats
│   ├── schemas/             # Schemas Pydantic
│   │   └── schemas.py       # Validação de dados
│   ├── routes/              # Endpoints da API
│   │   ├── users.py         # Rotas de usuários
│   │   ├── habits.py        # Rotas de hábitos
│   │   ├── habit_logs.py    # Rotas de logs
│   │   └── stats.py         # Rotas de estatísticas
│   ├── utils/               # Utilitários
│   │   └── dependencies.py  # Dependências
│   └── main.py              # Aplicação principal
├── tests/                   # Testes
│   └── test_main.py        # Testes básicos
├── scripts/                 # Scripts de automação
│   ├── start.sh            # Inicialização Linux/macOS
│   ├── deploy.sh           # Deploy
│   ├── init_db.sh          # Setup do banco
│   ├── generate_secret.sh  # Gerar SECRET_KEY
│   └── QUICK_REFERENCE.sh  # Referência rápida
├── Dockerfile              # Imagem Docker
├── docker-compose.yml      # Orquestração de containers
├── requirements.txt        # Dependências Python
├── .env.example            # Variáveis de ambiente
└── README.md              # Este arquivo
```

### Requisitos

- Docker e Docker Compose instalados
- (Opcional) Python 3.11+ para desenvolvimento local

---

## Instalação e Execução

### Com Docker (Recomendado)

#### 1. Clone ou extraia o projeto:
```bash
cd api
```

#### 2. Configure as variáveis de ambiente:
```bash
cp .env.example .env
```

Edite `.env` e configure as variáveis necessárias (SECRET_KEY, DB_PASSWORD, etc):
```env
DATABASE_URL=postgresql://user:password@db:5432/habits_db
SECRET_KEY=your-super-secret-key-change-in-production
```

#### 3. Inicie os containers:
```bash
docker-compose up -d
```

#### 4. Acesse a API:
- 🚀 API: http://localhost:8000
- 📚 Documentação Swagger: http://localhost:8000/docs
- 📘 Documentação ReDoc: http://localhost:8000/redoc

### Desenvolvimento Local

#### 1. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

#### 2. Instale as dependências com uv:
```bash
uv sync
```

#### 3. Configure as variáveis de ambiente:
```bash
cp .env.example .env
```

#### 4. Inicie o servidor de desenvolvimento:
```bash
uvicorn app.main:app --reload
```

---

## Documentação da API

### Autenticação

Todas as rotas protegidas requerem um token JWT no header `Authorization`:

```
Authorization: Bearer {token}
```

#### Obter Token

##### 1. Registrar novo usuário:
```bash
POST /users/register
Content-Type: application/json

{
  "name": "João Silva",
  "email": "joao@example.com",
  "password": "senhaSegura123"
}
```

##### 2. Fazer login:
```bash
POST /users/login
Content-Type: application/json

{
  "email": "joao@example.com",
  "password": "senhaSegura123"
}

Response:
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Fluxo Típico de Uso

#### 1. Criar Usuário
```bash
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "João Silva",
    "email": "joao@example.com",
    "password": "senhaSegura123"
  }'
```

#### 2. Fazer Login
```bash
curl -X POST "http://localhost:8000/users/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "joao@example.com",
    "password": "senhaSegura123"
  }'
```

Salve o `access_token` para usar em requisições subsequentes.

#### 3. Criar Hábito
```bash
curl -X POST "http://localhost:8000/habits" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Exercício",
    "description": "30 minutos de exercício",
    "frequency": "daily",
    "points": 10,
    "active": true
  }'
```

#### 4. Listar Hábitos
```bash
curl -X GET "http://localhost:8000/habits" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### 5. Registrar Conclusão
```bash
curl -X POST "http://localhost:8000/habits/1/logs" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

#### 6. Consultar Estatísticas
```bash
curl -X GET "http://localhost:8000/stats/me" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Endpoints da API

#### Autenticação

```
POST   /users/register          Registra novo usuário
POST   /users/login             Realiza login
GET    /users/me                Dados do usuário autenticado
```

#### Usuários

```
GET    /users/{user_id}         Obtém usuário por ID
PUT    /users/me                Atualiza usuário autenticado
DELETE /users/me                Deleta usuário autenticado
```

#### Hábitos

```
POST   /habits                  Cria novo hábito
GET    /habits                  Lista hábitos do usuário
GET    /habits/{habit_id}       Obtém detalhes do hábito
PUT    /habits/{habit_id}       Atualiza hábito
DELETE /habits/{habit_id}       Deleta hábito
```

#### Logs de Hábitos

```
POST   /habits/{habit_id}/logs              Cria log de hábito
GET    /habits/{habit_id}/logs              Lista logs
GET    /habits/{habit_id}/logs/{log_id}     Obtém log específico
PUT    /habits/{habit_id}/logs/{log_id}     Atualiza log
DELETE /habits/{habit_id}/logs/{log_id}     Deleta log
```

#### Estatísticas

```
GET    /stats/me                Estatísticas do usuário autenticado
GET    /stats/{user_id}         Estatísticas de um usuário
```

#### Saúde

```
GET    /health                  Health check da API
GET    /                        Informações da API
```

### Códigos de Status HTTP

| Código | Significado |
|--------|------------|
| 200 | OK - Requisição bem-sucedida |
| 201 | Created - Recurso criado com sucesso |
| 204 | No Content - Sucesso sem conteúdo |
| 400 | Bad Request - Dados inválidos |
| 401 | Unauthorized - Token inválido ou expirado |
| 404 | Not Found - Recurso não encontrado |
| 500 | Internal Server Error - Erro no servidor |

### Frequências Suportadas
- `daily` - Diário
- `weekly` - Semanal
- `monthly` - Mensal
- `yearly` - Anual
- `custom` - Personalizado

### Erros Comuns

#### 401 Unauthorized
**Causa:** Token inválido, expirado ou ausente
**Solução:** Faça login novamente e obtenha um novo token

#### 400 Bad Request
**Causa:** Dados inválidos na requisição
**Solução:** Verifique o formato dos dados enviados

#### 404 Not Found
**Causa:** Recurso não existe ou não pertence ao usuário
**Solução:** Verifique se o ID está correto e se você tem permissão

---

## Banco de Dados

### Modelos

#### User
```
id (PK): Integer
name: String
email: String (Unique)
password: String (Hashed)
created_at: DateTime
```

#### Habit
```
id (PK): Integer
user_id (FK): Integer
title: String
description: String (Optional)
frequency: String (daily, weekly, etc)
points: Integer (1-1000)
active: Boolean
created_at: DateTime
```

#### HabitLog
```
id (PK): Integer
habit_id (FK): Integer
date: DateTime
completed: Boolean
```

#### UserStats
```
id (PK): Integer
user_id (FK): Integer (Unique)
total_points: Integer
level: Integer
streak: Integer
```

---

## Deployment

### Pré-requisitos

- Docker 20.10+
- Docker Compose 2.0+
- Git
- Domínio configurado (para produção)

### Ambiente de Desenvolvimento

#### 1. Inicialização Rápida (Recomendado)

**Linux/macOS:**
```bash
chmod +x scripts/start.sh
./scripts/start.sh
```

**Windows:**
```bash
start.bat
```

#### 2. Inicialização Manual

```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Construir imagens
docker-compose build

# Iniciar containers
docker-compose up -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f api
```

#### 3. Acessar a Aplicação

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Ambiente de Produção

#### 1. Preparação

```bash
# Clonar repositório
git clone <seu-repositorio>
cd api

# Copiar configuração de produção
cp .env.example .env
```

#### 2. Configurar Variáveis de Ambiente

Edite `.env`:

```env
# Database
DATABASE_URL=postgresql://user:SENHA_FORTE@db:5432/habits_db

# JWT
SECRET_KEY=<gerar com: python3 -c "import secrets; print(secrets.token_urlsafe(32))">

# Outros
ENVIRONMENT=production
```

#### 3. Gerar SECRET_KEY

```bash
./scripts/generate_secret.sh
```

Copie a saída para a variável `SECRET_KEY` no `.env`.

#### 4. Deploy com Docker Compose

```bash
# Iniciar
docker-compose up -d

# Verificar status
docker-compose ps

# Ver logs
docker-compose logs -f api
```

#### 5. Verificar Saúde da API

```bash
curl https://sua-api.com/health
```

### Deploy em Servidores Específicos

#### AWS EC2

```bash
# Conectar à instância
ssh -i sua-chave.pem ubuntu@seu-ip

# Instalar Docker
sudo apt update
sudo apt install -y docker.io docker-compose

# Clonar projeto
git clone seu-repositorio
cd api

# Configurar .env
nano .env

# Iniciar
sudo docker-compose up -d
```

#### DigitalOcean App Platform

1. Conectar repositório GitHub
2. Selecionar branch principal
3. Configurar variáveis de ambiente:
   - `DATABASE_URL`
   - `SECRET_KEY`
   - `ENVIRONMENT=production`
4. Deploy automático

#### Heroku

```bash
# Login
heroku login

# Criar app
heroku create sua-api

# Adicionar PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Configurar variáveis
heroku config:set SECRET_KEY=sua-chave-aqui
heroku config:set ENVIRONMENT=production

# Deploy
git push heroku main
```

#### Docker Hub

```bash
# Login
docker login

# Fazer build
docker build -t seu-usuario/habits-api:latest .

# Push
docker push seu-usuario/habits-api:latest

# Pull em outro servidor
docker pull seu-usuario/habits-api:latest
```

### Backup do Banco de Dados

#### Backup Manual

```bash
# Backup PostgreSQL
docker-compose exec db pg_dump -U user habits_db > backup.sql

# Restore
docker-compose exec -T db psql -U user habits_db < backup.sql
```

#### Backup Automático (Cron)

```bash
# Criar script backup.sh
#!/bin/bash
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
docker-compose exec db pg_dump -U user habits_db > backups/backup_$TIMESTAMP.sql

# Adicionar ao crontab (executar diariamente)
0 2 * * * /home/usuario/api/backup.sh
```

### Monitoramento

#### Health Check

```bash
# Verificar aplicação
curl http://localhost:8000/health

# Verificar banco
docker-compose ps
docker-compose logs db
```

#### Logs

```bash
# API
docker-compose logs -f api --tail 100

# Banco
docker-compose logs -f db

# Filtrar por erro
docker-compose logs api | grep ERROR
```

### Atualizar Aplicação

#### Com Git

```bash
# Puxar mudanças
git pull origin main

# Reconstruir imagens
docker-compose build --no-cache

# Reiniciar
docker-compose up -d

# Verificar
docker-compose ps
```

### Segurança em Produção

#### Checklist

- [ ] Alterar `SECRET_KEY` para algo seguro
- [ ] Usar HTTPS com certificado SSL
- [ ] Configurar CORS apropriadamente
- [ ] Usar senhas fortes para banco de dados
- [ ] Configurar firewall (apenas portas 80, 443)
- [ ] Habilitar backups automáticos
- [ ] Configurar alertas de erro
- [ ] Manter dependências atualizadas
- [ ] Revisar logs regularmente
- [ ] Implementar rate limiting

#### SSL/HTTPS com Nginx

```nginx
server {
    listen 443 ssl;
    server_name sua-api.com;

    ssl_certificate /etc/letsencrypt/live/sua-api.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/sua-api.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

server {
    listen 80;
    server_name sua-api.com;
    return 301 https://$server_name$request_uri;
}
```

---

## Estrutura do Projeto

### Diretórios Principais

```
api/
│
├── 📂 app/                              # Código-fonte principal
│   ├── __init__.py
│   ├── main.py                         # ⭐ Aplicação FastAPI
│   │
│   ├── 📂 core/                        # Configuração e segurança
│   │   ├── __init__.py
│   │   ├── config.py                   # ⭐ Settings e variáveis
│   │   └── security.py                 # ⭐ JWT e bcrypt
│   │
│   ├── 📂 database/                    # Banco de dados
│   │   ├── __init__.py
│   │   └── session.py                  # ⭐ SQLAlchemy setup
│   │
│   ├── 📂 models/                      # Modelos ORM
│   │   ├── __init__.py
│   │   └── models.py                   # ⭐ User, Habit, HabitLog, UserStats
│   │
│   ├── 📂 schemas/                     # Validação Pydantic
│   │   ├── __init__.py
│   │   └── schemas.py                  # ⭐ Schemas de validação
│   │
│   ├── 📂 routes/                      # Endpoints da API
│   │   ├── __init__.py
│   │   ├── users.py                    # ⭐ Endpoints users
│   │   ├── habits.py                   # ⭐ Endpoints habits
│   │   ├── habit_logs.py               # ⭐ Endpoints logs
│   │   └── stats.py                    # ⭐ Endpoints stats
│   │
│   └── 📂 utils/                       # Utilitários
│       ├── __init__.py
│       └── dependencies.py             # ⭐ Autenticação JWT
│
├── 📂 tests/                           # Suite de testes
│   ├── __init__.py
│   └── test_main.py                    # ⭐ Testes automatizados
│
├── 📂 scripts/                         # Scripts de automação
│   ├── start.sh                        # Inicialização Linux/macOS
│   ├── deploy.sh                       # Deploy
│   ├── init_db.sh                      # Setup do banco
│   ├── generate_secret.sh              # Gerar SECRET_KEY
│   └── QUICK_REFERENCE.sh              # Referência rápida
│
├── 🐳 DOCKER (2 arquivos)
│   ├── Dockerfile                      # ⭐ Multi-stage (prod-optimized)
│   └── docker-compose.yml              # ⭐ Orquestração
│
├── ⚙️  CONFIGURAÇÃO
│   ├── requirements.txt                # ⭐ Dependências Python
│   ├── .env.example                    # ⭐ Template variáveis env
│   ├── .gitignore                      # Arquivos Git ignorados
│   └── pytest.ini                      # Configuração testes
│
└── README.md                           # Este arquivo
```

---

## Testes

### Executar Testes com Docker

```bash
docker-compose exec api pytest
```

### Executar Testes Localmente

```bash
pytest
```

### Com cobertura de código

```bash
pytest --cov=app
```

---

## Segurança

### Práticas Implementadas

- ✅ Senhas com hash bcrypt
- ✅ Tokens JWT com expiração
- ✅ Validação de entrada com Pydantic
- ✅ CORS configurável
- ✅ Usuário não-root no Docker
- ✅ Variáveis sensíveis em `.env`

### Em Produção

- ⚠️ Altere a `SECRET_KEY` para algo forte e aleatório
- ⚠️ Configure `CORS_ORIGINS` apropriadamente
- ⚠️ Use HTTPS
- ⚠️ Configure senhas de banco fortes
- ⚠️ Mantenha dependências atualizadas

---

## Troubleshooting

### Container não inicia

```bash
# Verificar logs
docker-compose logs api

# Reconstruir container
docker-compose build --no-cache
```

### Erro de conexão com banco de dados

```bash
# Verificar saúde do container do banco
docker-compose ps

# Reiniciar banco de dados
docker-compose restart db
```

### Limpar dados

```bash
# Remover containers e volumes
docker-compose down -v
```

### Porta 8000 em uso

```bash
# Mude em docker-compose.yml
ports:
  - "8001:8000"  # Mudou de 8000 para 8001
```

---

## Desenvolvimento

### Adicionar Novas Dependências

```bash
# Com uv
uv add nova-dependencia

# Para devdependencies
uv add --dev pytest
```

### Executar Migrations (com Alembic)

```bash
alembic upgrade head
```

### Estrutura de Commits

- `feat:` nova funcionalidade
- `fix:` correção de bug
- `docs:` mudanças de documentação
- `style:` formatação (sem mudança funcional)
- `refactor:` refatoração (sem mudança funcional)
- `test:` adicionar/atualizar testes

---

## Variáveis de Ambiente

| Variável | Descrição | Padrão |
|----------|-----------|--------|
| `DATABASE_URL` | String de conexão PostgreSQL | - |
| `DATABASE_TEST_URL` | String de conexão para testes | - |
| `SECRET_KEY` | Chave secreta para JWT | - |
| `ENVIRONMENT` | development/production | development |
| `ALGORITHM` | Algoritmo JWT | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Expiração do token em minutos | 30 |
| `API_TITLE` | Título da API | Habits API |
| `API_VERSION` | Versão da API | 1.0.0 |
| `API_DESCRIPTION` | Descrição da API | API para gerenciamento de hábitos |

---

## Performance

- Database connection pooling
- Lazy loading de relacionamentos
- Indexação em campos-chave
- Health checks automáticos

---

## Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

---

## Licença

Este projeto está sob a licença MIT.

---

## Suporte

Para dúvidas ou problemas, abra uma issue no repositório ou consulte a referência rápida em `scripts/QUICK_REFERENCE.sh`.

---

**Desenvolvido com ❤️ usando FastAPI + PostgreSQL + Docker**

*Última atualização: Fevereiro de 2026*