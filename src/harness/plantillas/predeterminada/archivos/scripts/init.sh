#!/bin/bash

# ==============================================================================
# Script de Inicialización y Verificación de Entorno
# Propósito: Asegurar que el agente tiene todo lo necesario para operar.
# ==============================================================================

# Colores para la salida
GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}--- Iniciando Verificación de Entorno ---${NC}"

# 1. Verificar dependencias (Python 3 y Bun)
ERROR_DEP=0

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Error: Python 3 no está instalado o no está en el PATH.${NC}"
    ERROR_DEP=1
else
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✅ Python detectado: $PYTHON_VERSION${NC}"
fi

if ! command -v bun &> /dev/null; then
    echo -e "${RED}❌ Error: Bun no está instalado o no está en el PATH (requerido para las tools de OpenCode).${NC}"
    ERROR_DEP=1
else
    BUN_VERSION=$(bun --version)
    echo -e "${GREEN}✅ Bun detectado: $BUN_VERSION${NC}"
fi

if [ $ERROR_DEP -eq 1 ]; then
    echo -e "${RED}Hubo errores en las dependencias. Abortando.${NC}"
    exit 1
fi

# 2. Verificar archivos y carpetas críticas
# Definimos los elementos vitales para la operación del agente
FILES=(
    "AGENTS.md"
    "scripts/add_feature.py"
    "scripts/check.sh"
    "scripts/get_pending.py"
    "scripts/init.sh"
    "scripts/script_historico.py"
    "scripts/update_backlog.py"
    ".opencode/agents/implementer.md"
    ".opencode/agents/leader.md"
    ".opencode/agents/review.md"
    ".opencode/tools/add_feature.ts"
    ".opencode/tools/backlog.ts"
    ".opencode/tools/check.ts"
    ".opencode/tools/get_pending.ts"
    ".opencode/tools/historico.ts"
    ".opencode/tools/init.ts"
)

DIRS=(
    ".memoria"
    "docs"
    "scripts"
    ".opencode"
    ".opencode/agents"
    ".opencode/tools"
)

ERROR_FOUND=0

for dir in "${DIRS[@]}"; do
    if [ ! -d "$dir" ]; then
        echo -e "${RED}❌ Error: No se encontró el directorio crítico: $dir${NC}"
        ERROR_FOUND=1
    fi
done

for file in "${FILES[@]}"; do
    if [ ! -f "$file" ]; then
        echo -e "${RED}❌ Error: No se encontró el archivo crítico: $file${NC}"
        ERROR_FOUND=1
    fi
done

# Verificación especial para el backlog (puede ser .json o .json.tmpl)
if [ ! -f "backlog.json" ] && [ ! -f "backlog.json.tmpl" ]; then
    echo -e "${RED}❌ Error: No se encontró backlog.json ni su plantilla.${NC}"
    ERROR_FOUND=1
fi

if [ $ERROR_FOUND -eq 1 ]; then
    echo -e "${RED}Hubo errores en la verificación de archivos. Abortando.${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Archivos y directorios críticos verificados.${NC}"

# 3. Finalización exitosa
echo -e "\n${GREEN}================================================================${NC}"
echo -e "${GREEN}✨ TODO EN ORDEN: El entorno está listo para trabajar. ✨${NC}"
echo -e "${GREEN}================================================================${NC}"

exit 0
