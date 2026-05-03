"""Orquestador principal de generación de scaffolding."""

import logging
import os
from pathlib import Path
from string import Template

from harness.nucleo.excepciones import DestinoExistente, ErrorDeEscritura
from harness.nucleo.modelos import ConfiguracionProyecto, ResultadoGeneracion
from harness.plantillas.registro import DefinicionPlantilla

logger = logging.getLogger(__name__)


class Generador:
    """
    Genera la estructura de un proyecto a partir de una plantilla.

    Orquesta la creación de directorios, copia de archivos y
    aplicación de permisos. Usa string.Template para interpolación
    de variables en archivos .tmpl.
    """

    def __init__(self, plantilla: DefinicionPlantilla) -> None:
        self._plantilla = plantilla

    def generar(self, config: ConfiguracionProyecto) -> ResultadoGeneracion:
        """
        Genera la estructura completa del proyecto.

        Args:
            config: Configuración del proyecto a generar.

        Returns:
            Resultado con los directorios y archivos creados.

        Raises:
            DestinoExistente: Si el destino ya existe y no se forzó.
            ErrorDeEscritura: Si falla la escritura de algún archivo.
        """
        ruta_destino = config.ruta_completa
        resultado = ResultadoGeneracion()

        self._validar_destino(ruta_destino, config.forzar)
        self._crear_directorios(ruta_destino, resultado)
        self._copiar_archivos(ruta_destino, config, resultado)
        self._aplicar_permisos(ruta_destino)

        return resultado

    def _validar_destino(self, ruta: Path, forzar: bool) -> None:
        """Valida que el destino no exista o que se haya especificado --forzar."""
        if ruta.exists() and any(ruta.iterdir()) and not forzar:
            raise DestinoExistente(ruta)

    def _crear_directorios(
        self, ruta_destino: Path, resultado: ResultadoGeneracion
    ) -> None:
        """Crea la estructura de directorios definida en la plantilla."""
        for directorio in self._plantilla.directorios:
            ruta = ruta_destino / directorio
            ruta.mkdir(parents=True, exist_ok=True)
            resultado.directorios_creados.append(ruta)
            logger.debug("Directorio creado: %s", ruta)

    def _copiar_archivos(
        self,
        ruta_destino: Path,
        config: ConfiguracionProyecto,
        resultado: ResultadoGeneracion,
    ) -> None:
        """Copia los archivos de la plantilla al destino, aplicando interpolación."""
        directorio_fuente = self._plantilla.directorio_archivos
        variables = self._construir_variables(config)

        for archivo_fuente in sorted(directorio_fuente.rglob("*")):
            if archivo_fuente.is_dir():
                continue

            ruta_relativa = archivo_fuente.relative_to(directorio_fuente)
            self._procesar_archivo(
                archivo_fuente, ruta_relativa, ruta_destino, variables, resultado
            )

    def _procesar_archivo(
        self,
        archivo_fuente: Path,
        ruta_relativa: Path,
        ruta_destino: Path,
        variables: dict[str, str],
        resultado: ResultadoGeneracion,
    ) -> None:
        """Procesa un archivo: copia directa o con interpolación de variables."""
        nombre_destino = str(ruta_relativa)
        es_template = nombre_destino.endswith(".tmpl")

        if es_template:
            # Quitar la extensión .tmpl para el archivo final
            nombre_destino = nombre_destino.removesuffix(".tmpl")

        ruta_final = ruta_destino / nombre_destino

        try:
            ruta_final.parent.mkdir(parents=True, exist_ok=True)

            contenido = archivo_fuente.read_text(encoding="utf-8")

            if es_template:
                contenido = Template(contenido).safe_substitute(variables)

            ruta_final.write_text(contenido, encoding="utf-8")
            resultado.archivos_creados.append(ruta_final)
            logger.debug("Archivo creado: %s", ruta_final)

        except OSError as error:
            raise ErrorDeEscritura(
                f"No se pudo escribir '{ruta_final}': {error}"
            ) from error

    def _construir_variables(self, config: ConfiguracionProyecto) -> dict[str, str]:
        """Construye el diccionario de variables para interpolación."""
        return {
            "nombre_proyecto": config.nombre,
        }

    def _aplicar_permisos(self, ruta_destino: Path) -> None:
        """Aplica permisos de ejecución a los archivos marcados en la plantilla."""
        for archivo in self._plantilla.archivos_ejecutables:
            ruta = ruta_destino / archivo
            if ruta.exists():
                os.chmod(ruta, 0o755)
                logger.debug("Permisos de ejecución aplicados: %s", ruta)
