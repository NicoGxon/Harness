"""
Script para listar las features pendientes del backlog.json.

Adaptado a la estructura extendida del backlog que incluye:
- Criterios de aceptación (acceptance)
- Contadores de iteración por agente
- Reglas del proyecto (feature_gate, tdd_enforced, etc.)
"""

import argparse
import json
import logging
import os
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

# Estado que considera "pendiente" en el flujo de trabajo
ESTADO_PENDIENTE = "pending"


def _formatear_acceptance(criterios: list[str], indentacion: str = "      ") -> str:
    """Formatea la lista de criterios de aceptación como texto indentado."""
    if not criterios:
        return f"{indentacion}(sin criterios definidos)"
    return "\n".join(f"{indentacion}- {criterio}" for criterio in criterios)


def _mostrar_reglas(reglas: dict) -> None:
    """Muestra las reglas del proyecto extraídas del backlog."""
    max_iter = reglas.get("max_iteraciones_por_agente", "N/A")
    tdd = reglas.get("tdd_enforced", "")
    feature_gate = reglas.get("feature_gate", False)

    print("=== Reglas del Proyecto ===")
    print(f"  Feature Gate: {'✔' if feature_gate else '✘'}")
    print(f"  Máx. iteraciones por agente: {max_iter}")
    if tdd:
        print(f"  TDD: {tdd}")
    print()


def get_pending_features(ruta_backlog: str, mostrar_reglas: bool = False) -> None:
    """
    Lee el backlog y muestra las features en estado 'pending'.

    Incluye criterios de aceptación e iteraciones por agente,
    siguiendo la estructura extendida del backlog.json.

    Args:
        ruta_backlog: Ruta al archivo backlog.json.
        mostrar_reglas: Si True, muestra las reglas del proyecto al inicio.

    Raises:
        SystemExit: Si el archivo no existe o no es JSON válido.
    """
    if not os.path.exists(ruta_backlog):
        logger.error("No se encontró el archivo: %s", ruta_backlog)
        sys.exit(1)

    try:
        with open(ruta_backlog, "r", encoding="utf-8") as archivo:
            data = json.load(archivo)
    except json.JSONDecodeError as e:
        logger.error("El backlog no es un JSON válido: %s", e)
        sys.exit(1)
    except OSError as e:
        logger.error("Error al leer el backlog: %s", e)
        sys.exit(1)

    proyecto = data.get("project", "Desconocido")
    reglas = data.get("rules", {})
    features = data.get("features", [])

    print(f"\n📦 Proyecto: {proyecto}")
    print(f"   {data.get('description', '')}\n")

    if mostrar_reglas and reglas:
        _mostrar_reglas(reglas)

    pendientes = [f for f in features if f.get("status") == ESTADO_PENDIENTE]

    if not pendientes:
        print("✅ No hay features pendientes en el backlog.")
        return

    max_iter = reglas.get("max_iteraciones_por_agente", None)

    print(f"--- Features Pendientes ({len(pendientes)}) ---\n")
    for feature in pendientes:
        id_feature = feature.get("id", "?")
        nombre = feature.get("name", "")
        titulo = feature.get("title", "(sin título)")
        descripcion = feature.get("description", "(sin descripción)")
        contexto = feature.get("context_file", "(sin archivo de contexto)")
        criterios = feature.get("acceptance", [])
        iter_tester = feature.get("iteraciones_tester", 0)
        iter_coder = feature.get("iteraciones_coder", 0)

        print(f"[{id_feature}] {titulo}  ({nombre})")
        print(f"    Estado    : {ESTADO_PENDIENTE}")
        print(f"    Descripción: {descripcion}")
        print(f"    Contexto  : {contexto}")

        # Mostramos iteraciones con advertencia si se acerca al límite
        advertencia_tester = (
            f" ⚠ (límite: {max_iter})"
            if max_iter and iter_tester >= max_iter - 1
            else ""
        )
        advertencia_coder = (
            f" ⚠ (límite: {max_iter})"
            if max_iter and iter_coder >= max_iter - 1
            else ""
        )

        print(f"    Iteraciones Tester: {iter_tester}{advertencia_tester}")
        print(f"    Iteraciones Coder : {iter_coder}{advertencia_coder}")

        if criterios:
            print("    Criterios de Aceptación:")
            print(_formatear_acceptance(criterios))

        print("-" * 40)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Lista las features pendientes del backlog.json."
    )
    parser.add_argument(
        "--file",
        default="backlog.json",
        help="Ruta al archivo backlog.json (default: backlog.json)",
    )
    parser.add_argument(
        "--reglas",
        action="store_true",
        help="Muestra las reglas del proyecto al inicio del reporte",
    )

    args = parser.parse_args()
    get_pending_features(ruta_backlog=args.file, mostrar_reglas=args.reglas)
