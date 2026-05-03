#!/bin/bash

# ==============================================================================
# Script de Validación de Integridad (check.sh)
# Propósito: Validar que el código, la configuración y el estado sean consistentes.
# ==============================================================================

# Colores para la salida
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}--- Arnés: Iniciando Validación de Integridad ---${NC}"
FAILED=0

# 1. Validar sintaxis de archivos Python
echo -n "Checking Python syntax... "
if command -v python3 &> /dev/null; then
    # Buscamos todos los archivos .py y verificamos su sintaxis
    SYNTAX_ERRORS=$(find . -name "*.py" -not -path "*/.*" -exec python3 -m py_compile {} + 2>&1)
    if [ -z "$SYNTAX_ERRORS" ]; then
        echo -e "${GREEN}OK${NC}"
    else
        echo -e "${RED}FAILED${NC}"
        echo "$SYNTAX_ERRORS"
        FAILED=1
    fi
else
    echo -e "${YELLOW}SKIPPED (Python not found)${NC}"
fi

# 2. Validar que backlog.json sea un JSON válido (si existe)
if [ -f "backlog.json" ]; then
    echo -n "Checking backlog.json validity... "
    if python3 -c "import json; json.load(open('backlog.json'))" &> /dev/null; then
        echo -e "${GREEN}OK${NC}"
    else
        echo -e "${RED}INVALID JSON${NC}"
        FAILED=1
    fi
fi

# 3. Ejecutar tests con pytest (si existe la carpeta tests)
if [ -d "tests" ]; then
    echo -e "${BLUE}Running tests with pytest...${NC}"
    if python3 -m pytest tests/; then
        echo -e "${GREEN}✅ Tests passed${NC}"
    else
        echo -e "${RED}❌ Tests failed${NC}"
        FAILED=1
    fi
else
    echo -e "${YELLOW}ℹ️ No tests/ directory found, skipping pytest.${NC}"
fi

# 4. Verificación de archivos mandatorios del Agente
echo -n "Checking Agent navigation map (AGENTS.md)... "
if [ -f "AGENTS.md" ]; then
    echo -e "${GREEN}OK${NC}"
else
    echo -e "${RED}MISSING${NC}"
    FAILED=1
fi

# Resultado Final
echo "------------------------------------------------"
if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✅ INTEGRIDAD TOTAL: Todo el sistema está en orden.${NC}"
    exit 0
else
    echo -e "${RED}❌ FALLO DE INTEGRIDAD: Revisa los errores arriba.${NC}"
    exit 1
fi
