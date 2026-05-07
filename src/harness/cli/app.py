"""Punto de entrada del CLI de Harness."""

import logging
from pathlib import Path
from typing import Annotated

import typer

import harness.plantillas.hexagonal_python.definicion  # noqa: F401
import harness.plantillas.predeterminada.definicion  # noqa: F401

# Importar versión y dependencias de plantillas
from harness import __version__
from harness.cli.consola import (
    consola,
    mostrar_configuracion,
    mostrar_encabezado,
    mostrar_error,
    mostrar_exito,
    mostrar_resultado,
)
from harness.nucleo.excepciones import (
    DestinoExistente,
    HarnessError,
    PlantillaNoEncontrada,
)
from harness.nucleo.generador import Generador
from harness.nucleo.modelos import ConfiguracionProyecto
from harness.plantillas.registro import registro

logger = logging.getLogger(__name__)

app = typer.Typer(
    name="harness",
    help="🔧 Generador de estructura para proyectos de Harness Engineering para Agentes IA.",
    no_args_is_help=True,
    rich_markup_mode="rich",
)


def callback_version(value: bool) -> None:
    """Muestra la versión de la aplicación."""
    if value:
        consola.print(f"[bold cyan]Harness[/bold cyan] versión {__version__}")
        raise typer.Exit()


@app.callback(invoke_without_command=True)
def main_callback(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-v",
            help="Muestra la versión actual y sale.",
            callback=callback_version,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """CLI para generar proyectos de Harness Engineering."""
    pass


def _contar_archivos(directorio: Path) -> int:
    """Cuenta la cantidad de archivos en un directorio recursivamente."""
    if not directorio.exists():
        return 0
    return sum(1 for _ in directorio.rglob("*") if _.is_file())


@app.command()
def init(
    nombre_proyecto: Annotated[
        str,
        typer.Argument(help="Nombre del proyecto a generar."),
    ],
    plantilla: Annotated[
        str,
        typer.Option("--plantilla", "-p", help="Plantilla a utilizar."),
    ] = "Predeterminada",
    destino: Annotated[
        Path,
        typer.Option("--destino", "-d", help="Directorio destino."),
    ] = Path("."),
    forzar: Annotated[
        bool,
        typer.Option("--forzar", "-f", help="Sobreescribir si ya existe."),
    ] = False,
) -> None:
    """Genera la estructura de un nuevo proyecto para agentes de IA."""
    mostrar_encabezado()

    config = ConfiguracionProyecto(
        nombre=nombre_proyecto,
        plantilla=plantilla,
        destino=destino,
        forzar=forzar,
    )

    mostrar_configuracion(nombre_proyecto, plantilla, str(destino))

    try:
        definicion = registro.obtener(config.plantilla)
        generador = Generador(definicion)
        resultado = generador.generar(config)

        mostrar_resultado(resultado)
        mostrar_exito(nombre_proyecto)

    except PlantillaNoEncontrada as error:
        disponibles = ", ".join(p.nombre for p in registro.listar())
        mostrar_error(f"{error}\nPlantillas disponibles: {disponibles}")

    except DestinoExistente as error:
        mostrar_error(str(error))

    except HarnessError as error:
        mostrar_error(str(error))


@app.command(name="plantillas")
def listar_plantillas() -> None:
    """Lista las plantillas disponibles."""
    mostrar_encabezado()

    lista = registro.listar()

    if not lista:
        consola.print("[blue]No hay plantillas registradas.[/blue]")
        return

    consola.print("[bold blue]Plantillas disponibles:[/bold blue]\n")
    for p in lista:
        total_archivos = _contar_archivos(p.directorio_archivos)
        consola.print(f"  [cyan]•[/cyan] [bold cyan]{p.nombre}[/bold cyan]")
        consola.print(f"    {p.descripcion}")
        consola.print(
            f"    [blue]Directorios:[/blue] [cyan]{len(p.directorios)}[/cyan] | [blue]Archivos:[/blue] [cyan]{total_archivos}[/cyan]"
        )
        consola.print()


@app.command()
def info(
    nombre: Annotated[
        str,
        typer.Argument(help="Nombre de la plantilla."),
    ],
) -> None:
    """Muestra información detallada de una plantilla."""
    mostrar_encabezado()

    try:
        p = registro.obtener(nombre)
    except PlantillaNoEncontrada as error:
        mostrar_error(str(error))
        return

    consola.print(
        f"[bold blue]Plantilla:[/bold blue] [bold cyan]{p.nombre}[/bold cyan]\n"
    )
    consola.print(f"  {p.descripcion}\n")

    consola.print("[bold blue]Directorios que crea:[/bold blue]")
    for d in p.directorios:
        consola.print(f"  📁 [cyan]{d}[/cyan]")

    consola.print()
    consola.print("[bold blue]Archivos incluidos:[/bold blue]")
    if p.directorio_archivos.exists():
        for archivo in sorted(p.directorio_archivos.rglob("*")):
            if archivo.is_file():
                relativo = archivo.relative_to(p.directorio_archivos)
                consola.print(f"  📄 [cyan]{relativo}[/cyan]")

    if p.archivos_ejecutables:
        consola.print()
        consola.print("[bold blue]Archivos ejecutables:[/bold blue]")
        for e in p.archivos_ejecutables:
            consola.print(f"  ⚡ [cyan]{e}[/cyan]")
