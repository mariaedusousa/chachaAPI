#!/bin/bash

# Script de inicialização rápida do projeto

set -e

RESET='\033[0m'
BOLD='\033[1m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'

echo -e "${BOLD}${BLUE}🚀 Inicializando Habits API...${RESET}\n"

# 1. Verificar Docker
if ! command -v docker &> /dev/null; then
    echo -e "${YELLOW}⚠️  Docker não está instalado. Por favor instale Docker.${RESET}"
    exit 1
fi

echo -e "${GREEN}✓${RESET} Docker encontrado"

# 2. Verificar uv
if ! command -v uv &> /dev/null; then
    echo -e "${YELLOW}⚠️  uv não está instalado. Instalando...${RESET}"
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.cargo/bin:$PATH"
fi

echo -e "${GREEN}✓${RESET} uv encontrado"

# 3. Criar arquivo .env
if [ ! -f .env ]; then
    echo -e "${BLUE}📝 Criando arquivo .env...${RESET}"
    cp .env.example .env
    echo -e "${YELLOW}⚠️  Arquivo .env criado. Configure as variáveis se necessário.${RESET}"
fi

# 4. Sincronizar dependências
echo -e "\n${BLUE}📦 Sincronizando dependências com uv...${RESET}"
uv sync

# 5. Construir imagens Docker
echo -e "\n${BLUE}🔨 Construindo imagens Docker...${RESET}"
docker-compose build

# 6. Iniciar containers
echo -e "\n${BLUE}▶️  Iniciando containers...${RESET}"
docker-compose up -d

# 7. Aguardar API
echo -e "\n${BLUE}⏳ Aguardando API ficar disponível...${RESET}"
for i in {1..60}; do
    if curl -s http://localhost:8000/health > /dev/null 2>&1; then
        echo -e "${GREEN}✓${RESET} API está pronta!"
        break
    fi
    if [ $i -eq 60 ]; then
        echo -e "${YELLOW}⚠️  Timeout aguardando API${RESET}"
        exit 1
    fi
    sleep 1
done

# 8. Exibir informações
echo -e "\n${GREEN}${BOLD}✅ Inicialização concluída!${RESET}\n"
echo -e "${BOLD}Endpoints disponíveis:${RESET}"
echo -e "  🚀 API:        ${BLUE}http://localhost:8000${RESET}"
echo -e "  📚 Swagger:    ${BLUE}http://localhost:8000/docs${RESET}"
echo -e "  📘 ReDoc:      ${BLUE}http://localhost:8000/redoc${RESET}"
echo -e "\n${BOLD}Comandos úteis:${RESET}"
echo -e "  ${GREEN}uv sync${RESET}         - Sincronizar dependências"
echo -e "  ${GREEN}uv add ${GREEN}<PKG>${RESET}   - Adicionar novo pacote"
echo -e "  ${GREEN}make up${RESET}          - Inicia os containers"
echo -e "  ${GREEN}make down${RESET}        - Para os containers"
echo -e "  ${GREEN}make logs${RESET}        - Mostra logs da API"
echo -e "  ${GREEN}make test${RESET}        - Executa os testes"
echo -e "\n${BLUE}Para saber mais, leia README.md${RESET}\n"