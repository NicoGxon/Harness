import argparse
import json
import logging
import os
from datetime import datetime

logger = logging.getLogger(__name__)


def guardar_historico(id, tarea, agente, detalle, archivo, estado):
    os.makedirs(".memoria", exist_ok=True)
    registro = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "id": id,
        "tarea": tarea,
        "agente": agente,
        "detalle": detalle,
        "archivo": archivo,
        "estado": estado,
    }
    with open(".memoria/historico.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(registro) + "\n")
    logger.info("Histórico guardado.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", required=True)
    parser.add_argument("--tarea", required=True)
    parser.add_argument("--agente", required=True)
    parser.add_argument("--detalle", required=True)
    parser.add_argument("--archivo", required=True)
    parser.add_argument("--estado", required=True)
    args = parser.parse_args()
    guardar_historico(
        args.id, args.tarea, args.agente, args.detalle, args.archivo, args.estado
    )
