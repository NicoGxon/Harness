"""Tests para la interfaz de línea de comandos (CLI)."""

from typer.testing import CliRunner

from harness import __version__
from harness.cli.app import app

runner = CliRunner()


def test_version_callback():
    """Verifica que el flag --version muestra la versión y sale correctamente."""
    resultado = runner.invoke(app, ["--version"])
    assert resultado.exit_code == 0
    assert __version__ in resultado.stdout
    assert "Harness" in resultado.stdout


def test_ayuda_global():
    """Verifica que si no se pasan argumentos, se muestra la ayuda (por no_args_is_help=True)."""
    resultado = runner.invoke(app, [])
    assert resultado.exit_code == 2
    assert "Generador de estructura" in resultado.stdout
    assert "Commands" in resultado.stdout


def test_listar_plantillas():
    """Verifica que el comando plantillas lista las disponibles sin fallar."""
    resultado = runner.invoke(app, ["plantillas"])
    assert resultado.exit_code == 0
    assert "Plantillas disponibles:" in resultado.stdout
    assert "Predeterminada" in resultado.stdout


def test_info_plantilla_inexistente():
    """Verifica el manejo de error al pedir información de una plantilla que no existe."""
    resultado = runner.invoke(app, ["info", "plantilla_invalida"])
    # Typer sale con sys.exit(1) cuando llama a mostrar_error() (typer.Exit(code=1))
    assert resultado.exit_code == 1
    assert "Error:" in resultado.stdout
    assert "no encontrada" in resultado.stdout
