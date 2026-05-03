"""Tests del generador de scaffolding."""

import json
import stat

import pytest

# Importar para que se registre la plantilla base
import harness.plantillas.base.definicion  # noqa: F401
from harness.nucleo.excepciones import DestinoExistente
from harness.nucleo.generador import Generador
from harness.nucleo.modelos import ConfiguracionProyecto
from harness.plantillas.registro import registro


@pytest.fixture
def directorio_temporal(tmp_path):
    """Provee un directorio temporal limpio para cada test."""
    return tmp_path


@pytest.fixture
def plantilla_base():
    """Obtiene la plantilla base del registro."""
    return registro.obtener("base")


@pytest.fixture
def generador(plantilla_base):
    """Crea un generador con la plantilla base."""
    return Generador(plantilla_base)


class TestGeneradorCreacion:
    """Tests de creación exitosa de proyectos."""

    def test_genera_directorios_esperados(self, generador, directorio_temporal):
        """Verifica que se crean todos los directorios de la plantilla."""
        config = ConfiguracionProyecto(
            nombre="mi-proyecto", destino=directorio_temporal
        )

        resultado = generador.generar(config)

        directorios_esperados = [
            ".memoria/features",
            "app",
            "tests",
            "scripts",
            "docs",
        ]
        for directorio in directorios_esperados:
            ruta = directorio_temporal / "mi-proyecto" / directorio
            assert ruta.is_dir(), f"Directorio faltante: {directorio}"

        assert len(resultado.directorios_creados) == len(directorios_esperados)

    def test_genera_archivos_esperados(self, generador, directorio_temporal):
        """Verifica que se crean todos los archivos de la plantilla."""
        config = ConfiguracionProyecto(
            nombre="test-agente", destino=directorio_temporal
        )

        resultado = generador.generar(config)

        archivos_esperados = [
            "AGENTS.md",
            "backlog.json",
            "script_historico.py",
            ".memoria/INDEX.md",
            ".memoria/ESTADO_GLOBAL.md",
            ".memoria/features/01_init.md",
            "docs/arquitectura.md",
            "docs/convenciones.md",
            "scripts/check.sh",
        ]
        for archivo in archivos_esperados:
            ruta = directorio_temporal / "test-agente" / archivo
            assert ruta.is_file(), f"Archivo faltante: {archivo}"

        assert len(resultado.archivos_creados) == len(archivos_esperados)

    def test_interpola_nombre_proyecto_en_backlog(self, generador, directorio_temporal):
        """Verifica que $nombre_proyecto se reemplaza en backlog.json."""
        config = ConfiguracionProyecto(
            nombre="agente-ventas", destino=directorio_temporal
        )

        generador.generar(config)

        ruta_backlog = directorio_temporal / "agente-ventas" / "backlog.json"
        contenido = json.loads(ruta_backlog.read_text(encoding="utf-8"))

        assert contenido["project"] == "agente-ventas"

    def test_aplica_permisos_ejecutables(self, generador, directorio_temporal):
        """Verifica que check.sh tiene permisos de ejecución."""
        config = ConfiguracionProyecto(
            nombre="mi-proyecto", destino=directorio_temporal
        )

        generador.generar(config)

        ruta_check = directorio_temporal / "mi-proyecto" / "scripts" / "check.sh"
        permisos = ruta_check.stat().st_mode
        assert permisos & stat.S_IXUSR, "check.sh no tiene permiso de ejecución"


class TestGeneradorValidaciones:
    """Tests de validaciones y manejo de errores."""

    def test_bloquea_sobreescritura_sin_forzar(self, generador, directorio_temporal):
        """Verifica que no sobreescribe un directorio existente sin --forzar."""
        config = ConfiguracionProyecto(nombre="existente", destino=directorio_temporal)
        # Primera generación
        generador.generar(config)

        # Segunda generación sin --forzar debe fallar
        with pytest.raises(DestinoExistente):
            generador.generar(config)

    def test_permite_sobreescritura_con_forzar(self, generador, directorio_temporal):
        """Verifica que sobreescribe cuando se usa --forzar."""
        config = ConfiguracionProyecto(nombre="existente", destino=directorio_temporal)
        generador.generar(config)

        config_forzar = ConfiguracionProyecto(
            nombre="existente", destino=directorio_temporal, forzar=True
        )
        # No debe lanzar excepción
        resultado = generador.generar(config_forzar)
        assert len(resultado.archivos_creados) > 0

    def test_destino_vacio_no_bloquea(self, generador, directorio_temporal):
        """Un directorio destino vacío no debe bloquearse."""
        ruta_destino = directorio_temporal / "vacio"
        ruta_destino.mkdir()

        config = ConfiguracionProyecto(nombre="vacio", destino=directorio_temporal)
        # Debe funcionar porque aunque existe, está vacío
        resultado = generador.generar(config)
        assert len(resultado.archivos_creados) > 0
