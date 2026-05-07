---
name: python-conventions
description: >
  Python coding conventions and standards that the agent must always apply
  when writing, reviewing, or modifying code in `app/`. Activate this skill for
  any task involving writing functions, classes, error handling, logging,
  data models, or comments in Python — even if the user does not explicitly
  request it. If you are going to produce Python code, consult this skill first.
---

# Python Conventions — Coder

This skill defines the mandatory standards for all Python code written
in `app/`. Applying them is not optional: they are the project's quality baseline.

> **Golden rule**: The code says *what*, the comments say *why*.

---

## 1. Style and Typing

- Type hints are **mandatory** in every public function.
- Descriptive names; cryptic names (`x`, `tmp`, `calc`) are forbidden.
- Follow PEP 8 for formatting and line length.

```python
# ❌ Bad
def calc(x, y, z):
    return x + y + z

# ✅ Good
def calcular_total_con_impuesto(
    precio: float, cantidad: int, tasa_impuesto: float = 0.21
) -> float:
    """Calculates the total of a sales line with tax included."""
    return precio * cantidad * (1 + tasa_impuesto)
```

---

## 2. Docstrings

### Simple function
```python
def es_par(n: int) -> bool:
    """Returns True if n is an even number."""
    return n % 2 == 0
```

### Public or complex function
```python
def registrar_pago(monto: float, moneda: str = "ARS") -> dict:
    """
    Registers a payment in the accounting system.

    Args:
        monto: Positive value to process.
        moneda: ISO currency code (default: ARS).

    Returns:
        Dictionary with 'id_transaccion' and 'timestamp'.

    Raises:
        ValueError: If the amount is <= 0.
        ConexionError: If the accounting service does not respond.

    Example:
        >>> registrar_pago(150.0)
        {'id_transaccion': 'tx-123', 'timestamp': '2025-01-01T...'}
    """
```

### Classes
```python
class ConexionDB:
    """
    Manages the lifecycle of a PostgreSQL connection.

    Implements the Singleton pattern to avoid multiple simultaneous
    connections from the same process.

    Attributes:
        host: Database server address.
        puerto: Connection port (default 5432).
    """
```

---

## 3. Error Handling

- Catch **specific** exceptions. Never use `except Exception` as a general rule.
- Always log before re-raising.
- Define custom exceptions when the domain justifies it.

```python
# ❌ Bad
try:
    resultado = procesar_archivo("data.csv")
except Exception:
    pass

# ✅ Good
try:
    resultado = procesar_archivo("data.csv")
except FileNotFoundError as e:
    logger.error("File not found: %s", e)
    raise
except ValueError as e:
    logger.error("Invalid data format: %s", e)
    raise RuntimeError("Could not process the file.") from e
```

### Custom exceptions
```python
class ErrorAutenticacion(Exception):
    """Raised when the user's credentials are invalid."""


class LimiteExcedido(Exception):
    """Raised when the allowed number of attempts is exceeded."""

    def __init__(self, limite: int) -> None:
        super().__init__(f"Limit of {limite} attempts exceeded.")
        self.limite = limite
```

---

## 4. Logging — Never `print()`

Always use `logging`. The `print()` function is forbidden in `app/`.

```python
import logging

logger = logging.getLogger(__name__)

def sincronizar_datos(origen: str) -> None:
    logger.info("Starting synchronization from: %s", origen)
    try:
        logger.debug("Processed records: %d", 150)
    except TimeoutError as e:
        logger.warning("Timeout, retrying: %s", e)
    except Exception as e:
        logger.error("Critical failure: %s", e, exc_info=True)
        raise
```

| Level      | When to use it                                  |
|------------|------------------------------------------------|
| `DEBUG`    | Detailed information for debugging             |
| `INFO`     | Confirmation that something works              |
| `WARNING`  | Something unexpected but not critical          |
| `ERROR`    | Error that prevents an operation               |
| `CRITICAL` | Severe error that may stop the system          |

---

## 5. Data Models

- **Dataclass** for simple data without extra validation.
- **Pydantic** for APIs, configuration, or any external input.

```python
from dataclasses import dataclass
from pydantic import BaseModel, EmailStr

@dataclass
class Coordenada:
    latitud: float
    longitud: float
    etiqueta: str = ""

class SolicitudUsuario(BaseModel):
    nombre: str
    edad: int
    email: EmailStr
```

---

## 6. Context Managers

Always use `with` for resources that require releasing (files, connections, locks).

```python
# ❌ Bad
f = open("reporte.txt")
contenido = f.read()
f.close()

# ✅ Good
with open("reporte.txt", encoding="utf-8") as f:
    contenido = f.read()
```

---

## 7. Comprehensions and Generators

Prefer comprehensions over explicit loops when the logic is simple.
Use generators when working with large collections to save memory.

```python
# List comprehension
pares = [x for x in range(20) if x % 2 == 0]

# Dict comprehension
cuadrados = {x: x**2 for x in range(10)}

# Generator (evaluates element by element — memory efficient)
suma_pares = sum(x for x in range(1_000_000) if x % 2 == 0)
```

---

## 8. Comments with Value

Comments must explain **non-obvious decisions**, not repeat what the code already says.

```python
# ✅ Explains the why, not the what
# We use [-1] instead of .last() because of a known library bug
# with empty lists (see issue #234)
ultimo_registro = historial[-1]

# ✅ Warns about side effects
# IMPORTANT: this function modifies the original list (in-place)
def ordenar_por_fecha(eventos: list) -> None:
    eventos.sort(key=lambda e: e.fecha)

# ✅ TODOs with real context
# TODO(team): replace with API call when available (Q3 2025)
tipo_cambio = 1.08
```

---

## 9. Operating Rules (non-negotiable)

| Rule | Detail |
|-------|---------|
| No `print()` | Use `logging` always |
| No hardcoded credentials | Environment variables are mandatory |
| No dead code | Do not leave commented code blocks |
| No AI attribution | Do not add "Co-authored-by" in commits |
| No builds after changes | Do not run build processes |
