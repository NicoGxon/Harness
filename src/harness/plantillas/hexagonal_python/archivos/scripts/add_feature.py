import argparse
import json
import os
import sys


def add_feature(
    backlog_path: str, name: str, title: str, description: str, acceptance: list
):
    if not os.path.exists(backlog_path):
        print(f"Error: No se encontró el archivo {backlog_path}")
        sys.exit(1)

    try:
        with open(backlog_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error al leer el backlog: {e}")
        sys.exit(1)

    features = data.get("features", [])

    # Calcular el nuevo ID
    max_id = 0
    for f in features:
        try:
            current_id = int(f.get("id", 0))
            if current_id > max_id:
                max_id = current_id
        except ValueError:
            continue

    new_id = max_id + 1

    new_feature = {
        "id": new_id,
        "name": name,
        "title": title,
        "description": description,
        "acceptance": acceptance,
        "status": "pending",
        "context_file": f".memoria/features/{new_id}_{name}.md",
    }

    features.append(new_feature)
    data["features"] = features

    try:
        with open(backlog_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"✅ Nueva feature creada con ID {new_id}: {title}")
        print(f"📂 Archivo de contexto asignado: {new_feature['context_file']}")
    except Exception as e:
        print(f"Error al guardar el backlog: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Agrega una nueva feature al backlog.json"
    )
    parser.add_argument(
        "--name", required=True, help="Nombre corto (snake_case) de la feature"
    )
    parser.add_argument("--title", required=True, help="Título legible")
    parser.add_argument(
        "--description", required=True, help="Descripción de la feature"
    )
    parser.add_argument(
        "--acceptance",
        required=True,
        help="Criterios de aceptación (separados por pipe |)",
    )
    parser.add_argument(
        "--file", default="backlog.json", help="Ruta al archivo backlog.json"
    )

    args = parser.parse_args()

    # Convertir los criterios de aceptación de string separado por | a lista
    acceptance_list = [
        item.strip() for item in args.acceptance.split("|") if item.strip()
    ]

    add_feature(args.file, args.name, args.title, args.description, acceptance_list)
