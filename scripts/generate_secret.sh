#!/bin/bash
# Script para gerar SECRET_KEY segura

python3 -c "import secrets; print(secrets.token_urlsafe(32))"