"""Tests del sistema de plantillas y registro."""

import pytest

# Importar para que se registre la plantilla base
import harness.plantillas.base.definicion  # noqa: F401
from harness.nucleo.excepciones import PlantillaNoEncontrada
from harness.plantillas.registro import (
    DefinicionPlantilla,
    RegistroPlantillas,
    registro,
)


class TestRegistroPlantillas:
    """Tests del registry de plantillas."""

    def test_registro_global_contiene_plantilla_base(self):
        """La plantilla base debe estar auto-registrada."""
        assert registro.existe("base")

    def test_obtener_plantilla_existente(self):
        """Obtener una plantilla registrada devuelve su definición."""
        plantilla = registro.obtener("base")

        assert plantilla.nombre == "base"
        assert plantilla.directorio_archivos.exists()
        assert len(plantilla.directorios) > 0

    def test_obtener_plantilla_inexistente_lanza_excepcion(self):
        """Obtener una plantilla que no existe lanza PlantillaNoEncontrada."""
        with pytest.raises(PlantillaNoEncontrada, match="fantasma"):
            registro.obtener("fantasma")

    def test_listar_plantillas(self):
        """Listar devuelve todas las plantillas registradas."""
        lista = registro.listar()

        assert len(lista) >= 1
        nombres = [p.nombre for p in lista]
        assert "base" in nombres

    def test_registro_independiente(self):
        """Un registro nuevo empieza vacío."""
        reg = RegistroPlantillas()

        assert reg.listar() == []
        assert not reg.existe("base")

    def test_registrar_plantilla_personalizada(self, tmp_path):
        """Se puede registrar una plantilla nueva en un registro."""
        reg = RegistroPlantillas()

        plantilla = DefinicionPlantilla(
            nombre="custom",
            descripcion="Plantilla de prueba",
            directorios=["src", "tests"],
            directorio_archivos=tmp_path,
        )
        reg.registrar(plantilla)

        assert reg.existe("custom")
        assert reg.obtener("custom").descripcion == "Plantilla de prueba"


class TestPlantillaBase:
    """Tests específicos de la plantilla base."""

    def test_directorio_archivos_contiene_templates(self):
        """El directorio de archivos debe tener los templates esperados."""
        plantilla = registro.obtener("base")
        archivos = [
            f.relative_to(plantilla.directorio_archivos)
            for f in plantilla.directorio_archivos.rglob("*")
            if f.is_file()
        ]
        nombres = [str(a) for a in archivos]

        assert "AGENTS.md" in nombres
        assert "backlog.json.tmpl" in nombres
        assert "script_historico.py" in nombres

    def test_archivos_ejecutables_definidos(self):
        """La plantilla debe declarar qué archivos son ejecutables."""
        plantilla = registro.obtener("base")

        assert "scripts/check.sh" in plantilla.archivos_ejecutables

    def test_archivos_con_variables_definidos(self):
        """La plantilla debe declarar qué archivos tienen variables."""
        plantilla = registro.obtener("base")

        assert "backlog.json.tmpl" in plantilla.archivos_con_variables
