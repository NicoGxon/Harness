"""Helpers de output para el CLI usando Rich (integrado en Typer)."""

import typer
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from harness import __version__
from harness.nucleo.modelos import ResultadoGeneracion

consola = Console()


def mostrar_encabezado() -> None:
    """Muestra el encabezado del CLI con panel Rich."""
    titulo = Text("Harness", style="bold cyan")
    titulo.append(f" v{__version__}", style="dim")
    subtitulo = Text(
        "Generador de estructura para proyectos de Harness Engineering para Agentes IA",
        style="italic",
    )

    panel = Panel(
        subtitulo,
        title=titulo,
        border_style="cyan",
        padding=(1, 2),
    )
    consola.print(panel)


def mostrar_configuracion(nombre: str, plantilla: str, destino: str) -> None:
    """Muestra la configuración que se va a usar para la generación."""
    consola.print(f"  [bold blue]📦 Plantilla:[/bold blue] [cyan]{plantilla}[/cyan]")
    consola.print(f"  [bold blue]📁 Destino:[/bold blue]   [cyan]{destino}/{nombre}[/cyan]")
    consola.print()


def mostrar_resultado(resultado: ResultadoGeneracion) -> None:
    """Muestra el resultado detallado de la generación."""
    for directorio in resultado.directorios_creados:
        consola.print(f"  [green]✅ Directorio:[/green] {directorio}")

    for archivo in resultado.archivos_creados:
        consola.print(f"  [green]✅ Archivo:[/green]    {archivo}")

    for archivo in resultado.archivos_omitidos:
        consola.print(f"  [blue]⏭️  Omitido:[/blue]   [cyan]{archivo}[/cyan]")

    consola.print()


def mostrar_exito(nombre: str) -> None:
    """Muestra el mensaje final de éxito con panel Rich."""
    consola.print(
        Panel(
            f"[bold green]¡Arnés generado con éxito![/bold green]\n"
            f"Ya podés abrir [cyan]{nombre}[/cyan] en tu IDE "
            "e iniciar tu agente.",
            border_style="green",
            padding=(1, 2),
        )
    )


def mostrar_error(mensaje: str) -> None:
    """Muestra un mensaje de error y termina la ejecución."""
    consola.print(f"[bold red]❌ Error:[/bold red] {mensaje}")
    raise typer.Exit(code=1)
