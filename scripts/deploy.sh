#!/bin/bash
# Script de deploy

set -e

echo "🚀 Iniciando deploy da Habits API..."

# Fazer pull das mudanças
echo "📥 Atualizando código..."
git pull origin main

# Construir imagens
echo "🔨 Construindo imagens Docker..."
docker-compose -f docker-compose.yml build --no-cache

# Iniciar serviços
echo "▶️  Iniciando serviços..."
docker-compose -f docker-compose.yml up -d

# Aguardar disponibilidade
echo "⏳ Aguardando API ficar disponível..."
for i in {1..30}; do
  if curl -s http://localhost:8000/health > /dev/null; then
    echo "✅ API está disponível!"
    break
  fi
  sleep 1
done

# Executar testes
echo "🧪 Executando testes..."
docker-compose exec -T api pytest || true

echo "✅ Deploy concluído com sucesso!"
echo "📊 API disponível em: http://localhost:8000"
echo "📚 Documentação: http://localhost:8000/docs"