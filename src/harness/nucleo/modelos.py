"""Modelos del dominio para la generación de scaffolding."""

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ConfiguracionProyecto:
    """
    Configuración completa para generar un scaffold.

    Attributes:
        nombre: Nombre del proyecto a generar.
        plantilla: Nombre de la plantilla a utilizar.
        destino: Directorio donde se creará el proyecto.
        forzar: Si True, sobreescribe archivos existentes.
    """

    nombre: str
    plantilla: str = "base"
    destino: Path = field(default_factory=lambda: Path("."))
    forzar: bool = False

    @property
    def ruta_completa(self) -> Path:
        """Ruta final donde se genera el proyecto."""
        return self.destino / self.nombre


@dataclass
class ResultadoGeneracion:
    """
    Resultado de una operación de generación.

    Attributes:
        directorios_creados: Directorios creados exitosamente.
        archivos_creados: Archivos escritos exitosamente.
        archivos_omitidos: Archivos que ya existían y no se forzó sobreescritura.
    """

    directorios_creados: list[Path] = field(default_factory=list)
    archivos_creados: list[Path] = field(default_factory=list)
    archivos_omitidos: list[Path] = field(default_factory=list)
