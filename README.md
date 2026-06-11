# Harness

**Harness** es un generador de estructura de proyectos (scaffolding) pensado para agentes de Inteligencia Artificial. Facilita la creación rápida y estandarizada de entornos con reglas, memoria, validaciones e instrucciones ya configuradas.

Está desarrollado bajo los principios de Clean Architecture y utiliza Typer para proporcionar una Interfaz de Línea de Comandos (CLI) robusta y con excelente experiencia de usuario.

## Requisitos

- Python >= 3.14
- [uv](https://docs.astral.sh/uv/) (Gestor de paquetes recomendado)

## Instalación

1. Clona el repositorio:
   ```bash
   git clone https://github.com/NicoGxon/Harness.git
   cd Harness
   ```

2. Instala las dependencias y el proyecto en modo desarrollo usando `uv`:
   ```bash
   uv sync
   ```

## Estructura del Proyecto

El código está organizado siguiendo un layout `src/` estándar para facilitar el empaquetado y aislamiento:

```text
Harness/
├── pyproject.toml           # Configuración del proyecto y dependencias (hatchling + uv)
├── main.py                  # Archivo de entrada para desarrollo local
├── tests/                   # Suite de tests con pytest
│   ├── test_cli.py          # Tests de la interfaz de consola
│   └── ...                  # Tests de dominio
└── src/
    └── harness/
        ├── __init__.py      # Expone la versión de la herramienta
        ├── __main__.py      # Permite la ejecución del paquete como módulo
        ├── cli/             # Capa de presentación (Typer + Rich)
        │   ├── app.py       # Punto de entrada de la CLI
        │   └── consola.py   # Helpers para output visual
        ├── nucleo/          # Capa de dominio y casos de uso
        │   ├── generador.py # Lógica pura de generación (copia de archivos, variables)
        │   ├── modelos.py   # Dataclasses de configuración
        │   └── excepciones.py
        └── plantillas/      # Sistema de Templates (Patrón Registry)
            ├── registro.py  # Administrador central de plantillas
            └── predeterminada/        # Plantilla predeterminada
                ├── definicion.py  # Metadata de la plantilla
                └── archivos/      # Archivos físicos que se copiarán
```

## Arquitectura

El proyecto está diseñado bajo una **Arquitectura Limpia**, separando las responsabilidades de forma estricta:

1. **CLI (`harness.cli`)**: Maneja exclusivamente la interacción con el usuario. Se encarga de parsear los comandos de Typer, recolectar los argumentos e imprimir mensajes de colores usando Rich. No sabe *cómo* se generan los archivos, solo invoca al núcleo.
2. **Núcleo (`harness.nucleo`)**: Contiene la lógica de negocio. El `Generador` recibe una configuración, valida que el destino sea seguro (evitando sobreescrituras accidentales) y se encarga de crear directorios, copiar archivos e interpolar variables (por ejemplo, insertar el nombre del proyecto en `backlog.json`).
3. **Plantillas (`harness.plantillas`)**: Funciona mediante el **Patrón Registry** (Open/Closed Principle). En lugar de tener los templates hardcodeados en la lógica, el sistema permite que las plantillas se "auto-registren" aportando su propia metadata (qué directorios crean, qué archivos necesitan variables, etc.) y los archivos físicos listos para usar.

## Uso de la CLI

Una vez instalado, podés ejecutar la CLI mediante `uv run harness` o como módulo usando `python -m harness`. Para desarrollo rápido, podés ejecutar `python main.py`.

### Comandos Generales
- `harness --version` o `-v`: Muestra la versión actual de la herramienta.
- `harness --help`: Muestra la ayuda global.

### Inicializar un nuevo proyecto

Para crear un agente (utilizando la plantilla predeterminada):

```bash
uv run harness init nombre-del-agente
```

Opciones:
- `--destino /ruta` o `-d /ruta`: Cambia el directorio donde se generará la carpeta. (Por defecto `./`).
- `--plantilla nombre` o `-p nombre`: Permite elegir otra plantilla. (Por defecto `Predeterminada`).
- `--forzar` o `-f`: Sobreescribe los archivos en el destino si la carpeta ya contiene datos.

### Consultar Plantillas

Podés ver las plantillas de scaffolding disponibles:

```bash
uv run harness plantillas
```

Si querés ver el detalle de qué directorios y archivos crea una plantilla en particular:

```bash
uv run harness info Predeterminada
```

## ¿Cómo añadir nuevas plantillas?

Harness está diseñado para ser extensible. Si querés agregar un nuevo tipo de scaffolding (por ejemplo, para una arquitectura diferente de agentes), seguí estos pasos:

1. **Creá el directorio de la plantilla**: Dentro de `src/harness/plantillas/`, creá una carpeta con el nombre de tu plantilla (ej. `mi_plantilla/`).
2. **Añadí los archivos físicos**: Creá una carpeta `archivos/` dentro de tu nueva plantilla y colocá ahí toda la estructura de archivos y carpetas que querés que se genere.
   - Si algún archivo necesita el nombre del proyecto, agregale la extensión `.tmpl` (ej: `config.json.tmpl`) y usá la variable `$nombre_proyecto` en el contenido.
3. **Creá la definición**: Creá un archivo `definicion.py` junto a tu carpeta `archivos/`:
   ```python
   from pathlib import Path
   from harness.plantillas.registro import DefinicionPlantilla, registro

   DIRECTORIO_ARCHIVOS = Path(__file__).parent / "archivos"

   mi_plantilla = DefinicionPlantilla(
       nombre="mi_plantilla",
       descripcion="Descripción de mi nueva plantilla.",
       directorios=[
           "src",
           "tests"
       ],
       directorio_archivos=DIRECTORIO_ARCHIVOS,
       archivos_con_variables=["config.json.tmpl"], # Opcional
       archivos_ejecutables=["scripts/run.sh"],     # Opcional
   )

   # Este paso es clave: registra la plantilla en el sistema central
   registro.registrar(mi_plantilla)
   ```
4. **Importá tu plantilla en el CLI**: Para que el registro funcione automáticamente al ejecutar el comando, asegurate de importar `definicion.py` en `src/harness/cli/app.py`:
   ```python
   import harness.plantillas.mi_plantilla.definicion  # noqa: F401
   ```

¡Listo! Si ejecutás `uv run harness plantillas`, tu nueva creación ya estará listada y lista para usarse.

## Tests

El proyecto utiliza `pytest`. Para correr la suite de tests completa:

```bash
uv run pytest tests/ -v
```
