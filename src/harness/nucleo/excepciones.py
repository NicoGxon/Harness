"""Excepciones del dominio de Harness."""

from pathlib import Path


class HarnessError(Exception):
    """Excepción base del proyecto."""


class PlantillaNoEncontrada(HarnessError):
    """La plantilla solicitada no existe en el registro."""

    def __init__(self, nombre: str) -> None:
        self.nombre = nombre
        super().__init__(f"Plantilla '{nombre}' no encontrada.")


class DestinoExistente(HarnessError):
    """El directorio destino ya tiene archivos y no se usó --forzar."""

    def __init__(self, ruta: Path) -> None:
        self.ruta = ruta
        super().__init__(
            f"El destino '{ruta}' ya existe. "
            "Usá --forzar para sobreescribir."
        )


class ErrorDeEscritura(HarnessError):
    """No se pudo escribir un archivo al disco."""
