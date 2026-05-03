import argparse
import json
import os
import sys


def get_pending_features(backlog_path: str):
    if not os.path.exists(backlog_path):
        print(f"Error: No se encontró el archivo {backlog_path}")
        sys.exit(1)

    try:
        with open(backlog_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error al leer el backlog: {e}")
        sys.exit(1)

    pending = [f for f in data.get("features", []) if f.get("status") == "pending"]

    if not pending:
        print("No hay tareas pendientes en el backlog.")
        return

    print(f"--- Tareas Pendientes ({len(pending)}) ---")
    for f in pending:
        print(f"[{f.get('id')}] {f.get('title')}")
        print(f"    Descripción: {f.get('description')}")
        print(f"    Contexto: {f.get('context_file')}")
        print("-" * 20)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Lista las features pendientes del backlog.json"
    )
    parser.add_argument(
        "--file", default="backlog.json", help="Ruta al archivo backlog.json"
    )

    args = parser.parse_args()
    get_pending_features(args.file)
