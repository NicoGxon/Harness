import argparse
import json
import os
import sys


def update_feature_status(backlog_path: str, feature_id: str, new_status: str):
    if not os.path.exists(backlog_path):
        print(f"Error: No se encontró el archivo {backlog_path}")
        sys.exit(1)

    try:
        with open(backlog_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error al leer el backlog: {e}")
        sys.exit(1)

    found = False
    # El ID puede venir como string o int dependiendo de cómo esté en el JSON
    # Intentamos convertir a int si es posible para comparar
    try:
        search_id = int(feature_id)
    except ValueError:
        search_id = feature_id

    for feature in data.get("features", []):
        if str(feature.get("id")) == str(search_id):
            feature["status"] = new_status
            found = True
            break

    if not found:
        print(f"Error: No se encontró la feature con ID {feature_id}")
        sys.exit(1)

    try:
        with open(backlog_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✅ Estado de la feature {feature_id} actualizado a '{new_status}'")
    except Exception as e:
        print(f"Error al guardar el backlog: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Actualiza el estado de una feature en backlog.json"
    )
    parser.add_argument("--id", required=True, help="ID de la feature")
    parser.add_argument("--status", required=True, help="Nuevo estado de la feature")
    parser.add_argument(
        "--file", default="backlog.json", help="Ruta al archivo backlog.json"
    )

    args = parser.parse_args()
    update_feature_status(args.file, args.id, args.status)
