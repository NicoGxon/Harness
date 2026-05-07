# Hexagonal Architecture (Ports and Adapters)

This document is the architectural reference for the project. The `@orchestrator` MUST rely on it to design plans. The `@coder` MUST respect it in every line they write.

---

## 1. Fundamental Principle

The **Hexagonal Architecture** (also called Ports and Adapters) isolates the business core from everything external. The domain knows nothing about the outside world: not databases, not HTTP, not the console.

```
┌─────────────────────────────────────────────────────┐
│                     Outside World                   │
│   (HTTP, CLI, DB, External APIs, files, etc.)       │
└───────────────┬─────────────────────┬───────────────┘
                │ ADAPTERS            │ ADAPTERS
                │ (input)             │ (output)
┌───────────────▼─────────────────────▼───────────────┐
│                     PORTS                           │
│         (Interfaces/ABCs defined in domain)         │
├─────────────────────────────────────────────────────┤
│                    APPLICATION                      │
│              (Use Cases, Services)                  │
├─────────────────────────────────────────────────────┤
│                     DOMAIN                          │
│          (Entities, Value Objects, Rules)           │
└─────────────────────────────────────────────────────┘
```

---

## 2. Dependency Law (CRITICAL)

Dependencies only point **inwards**. Never outwards.

```
interfaces → application → domain
infrastructure → (implements ports of) domain
```

| Layer | Can import from | NEVER can import from |
|------|------------------|------------------------|
| `dominio/` | Only Python stdlib | `aplicacion/`, `infraestructura/`, `interfaces/` |
| `aplicacion/` | `dominio/` | `infraestructura/`, `interfaces/` |
| `infraestructura/` | `dominio/` (ports) | `aplicacion/`, `interfaces/` |
| `interfaces/` | `aplicacion/` | `infraestructura/` directly |

---

## 3. Directory Structure

```
app/
├── dominio/
│   ├── __init__.py
│   ├── modelos/           # Entities and Value Objects — without external dependencies
│   │   └── __init__.py
│   └── puertos/           # ABCs / Protocols defining contracts
│       └── __init__.py
│
├── aplicacion/
│   ├── __init__.py
│   ├── casos_de_uso/      # One file per use case (RegisterUser, etc.)
│   │   └── __init__.py
│   └── servicios/         # Application services that orchestrate multiple use cases
│       └── __init__.py
│
├── infraestructura/
│   ├── __init__.py
│   ├── adaptadores/       # Concrete implementations of external ports
│   │   └── __init__.py
│   ├── repositorios/      # Concrete implementations of persistence ports
│   │   └── __init__.py
│   └── config/            # Environment variables, system configuration
│       └── __init__.py
│
└── interfaces/
    ├── __init__.py
    ├── api/               # HTTP Routes (FastAPI, Flask, etc.)
    │   └── __init__.py
    └── cli/               # Command-line commands (Typer, Click)
        └── __init__.py

tests/                     # Mirrors the app/ structure
├── conftest.py            # Global fixtures, test object factories
├── dominio/
├── aplicacion/
├── infraestructura/
├── interfaces/
└── integracion/
```

---

## 4. Patterns by Layer

### Domain: Entities and Value Objects

```python
# app/dominio/modelos/usuario.py
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Email:
    """Value Object that guarantees a valid email format."""
    valor: str

    def __post_init__(self) -> None:
        if "@" not in self.valor:
            raise ValueError(f"Invalid email: {self.valor}")


@dataclass
class Usuario:
    """Core domain entity. Without external dependencies."""
    id: int
    nombre: str
    email: Email
    creado_en: datetime

    @classmethod
    def crear(cls, id: int, nombre: str, email_str: str) -> "Usuario":
        """Factory method with domain validations."""
        return cls(
            id=id,
            nombre=nombre,
            email=Email(email_str),
            creado_en=datetime.now(),
        )
```

### Domain: Ports (Interfaces)

```python
# app/dominio/puertos/repositorio_usuario.py
from abc import ABC, abstractmethod
from dominio.modelos.usuario import Usuario


class RepositorioUsuario(ABC):
    """Port defining the user persistence contract."""

    @abstractmethod
    def guardar(self, usuario: Usuario) -> None:
        """Persists a user."""
        ...

    @abstractmethod
    def buscar_por_id(self, id: int) -> Usuario | None:
        """Searches for a user by ID. Returns None if it does not exist."""
        ...
```

### Application: Use Cases

```python
# app/aplicacion/casos_de_uso/registrar_usuario.py
import logging
from dominio.modelos.usuario import Usuario
from dominio.puertos.repositorio_usuario import RepositorioUsuario

logger = logging.getLogger(__name__)


class RegistrarUsuario:
    """
    Use case: Register a new user in the system.

    Args:
        repositorio: Persistence port (injected).
    """

    def __init__(self, repositorio: RepositorioUsuario) -> None:
        self._repositorio = repositorio

    def ejecutar(self, nombre: str, email: str) -> Usuario:
        """
        Registers a new user.

        Args:
            nombre: Full name of the user.
            email: Valid email address.

        Returns:
            The registered user.

        Raises:
            ValueError: If the email has an invalid format.
        """
        logger.info("Registering user with email: %s", email)
        usuario = Usuario.crear(id=self._generar_id(), nombre=nombre, email_str=email)
        self._repositorio.guardar(usuario)
        return usuario

    def _generar_id(self) -> int:
        # TODO(team): Replace with DB sequence when available
        import random
        return random.randint(1000, 9999)
```

### Infrastructure: Concrete Adapter

```python
# app/infraestructura/repositorios/repositorio_usuario_sqlite.py
import sqlite3
from dominio.modelos.usuario import Email, Usuario
from dominio.puertos.repositorio_usuario import RepositorioUsuario


class RepositorioUsuarioSQLite(RepositorioUsuario):
    """Concrete adapter: implements the port using SQLite."""

    def __init__(self, ruta_db: str) -> None:
        self._conexion = sqlite3.connect(ruta_db)

    def guardar(self, usuario: Usuario) -> None:
        cursor = self._conexion.cursor()
        cursor.execute(
            "INSERT INTO usuarios (id, nombre, email) VALUES (?, ?, ?)",
            (usuario.id, usuario.nombre, usuario.email.valor),
        )
        self._conexion.commit()

    def buscar_por_id(self, id: int) -> Usuario | None:
        cursor = self._conexion.cursor()
        fila = cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id,)).fetchone()
        if not fila:
            return None
        return Usuario.crear(id=fila[0], nombre=fila[1], email_str=fila[2])
```

---

## 5. Testing Guide by Layer

| Layer | What to mock | How to test |
|------|------------|--------------|
| `dominio/` | Nothing (zero external dependencies) | Test pure logic with direct asserts |
| `aplicacion/` | The ports (use `MagicMock`) | Inject mocks, verify calls |
| `infraestructura/` | External I/O (DB, HTTP) | Use in-memory DB (`:memory:`), HTTP stubs |
| `interfaces/` | Use cases | Test that the endpoint/CLI calls correctly |
| `integracion/` | Nothing | Test the complete flow with real data |
