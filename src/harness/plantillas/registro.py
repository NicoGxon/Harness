"""Registry central de plantillas disponibles."""

import logging
from dataclasses import dataclass, field
from pathlib import Path

from harness.nucleo.excepciones import PlantillaNoEncontrada

logger = logging.getLogger(__name__)


@dataclass
class DefinicionPlantilla:
    """
    Define la metadata y estructura de una plantilla de scaffold.

    Attributes:
        nombre: Identificador único de la plantilla.
        descripcion: Descripción legible para el usuario.
        directorios: Lista de directorios a crear en el proyecto destino.
        directorio_archivos: Ruta al directorio con los archivos template.
        archivos_con_variables: Archivos que requieren interpolación de variables.
        archivos_ejecutables: Archivos que necesitan permisos de ejecución.
    """

    nombre: str
    descripcion: str
    directorios: list[str]
    directorio_archivos: Path
    archivos_con_variables: list[str] = field(default_factory=list)
    archivos_ejecutables: list[str] = field(default_factory=list)


class RegistroPlantillas:
    """
    Registry central de plantillas disponibles.

    Implementa el patrón Registry para permitir agregar nuevas
    plantillas sin modificar código existente (Open/Closed Principle).
    """

    def __init__(self) -> None:
        self._plantillas: dict[str, DefinicionPlantilla] = {}

    def registrar(self, plantilla: DefinicionPlantilla) -> None:
        """Registra una plantilla en el registry."""
        logger.debug("Registrando plantilla: %s", plantilla.nombre)
        self._plantillas[plantilla.nombre] = plantilla

    def obtener(self, nombre: str) -> DefinicionPlantilla:
        """
        Obtiene una plantilla por nombre.

        Args:
            nombre: Identificador de la plantilla.

        Returns:
            La definición de la plantilla solicitada.

        Raises:
            PlantillaNoEncontrada: Si la plantilla no existe.
        """
        if nombre not in self._plantillas:
            raise PlantillaNoEncontrada(nombre)
        return self._plantillas[nombre]

    def listar(self) -> list[DefinicionPlantilla]:
        """Lista todas las plantillas registradas."""
        return list(self._plantillas.values())

    def existe(self, nombre: str) -> bool:
        """Verifica si una plantilla existe en el registro."""
        return nombre in self._plantillas


# Instancia global del registro — punto de acceso único
registro = RegistroPlantillas()
