"""Definición de la plantilla base para scaffolding de agentes IA."""

from pathlib import Path

from harness.plantillas.registro import DefinicionPlantilla, registro

DIRECTORIO_ARCHIVOS = Path(__file__).parent / "archivos"

plantilla_base = DefinicionPlantilla(
    nombre="PythonHexagonal",
    descripcion=(
        "Arquitectura Hexagonal y TDD obligatorio"
        "Coreografía: Orchestrator → Tester → Coder → Reviewer."
    ),
    directorios=[
        ".agents/skills",
        ".opencode/agents",
        ".opencode/tools",
        ".memoria/features",
        "app",
        "tests",
        "scripts",
        "docs",
    ],
    directorio_archivos=DIRECTORIO_ARCHIVOS,
    archivos_con_variables=["backlog.json.tmpl", ".memoria/features/01_init.md.tmpl"],
    archivos_ejecutables=[
        "scripts/check.sh",
        "scripts/init.sh",
        "scripts/script_historico.py",
        "scripts/update_backlog.py",
        "scripts/add_feature.py",
        "scripts/get_pending.py",
    ],
)

# Auto-registro al importar este módulo
registro.registrar(plantilla_base)
