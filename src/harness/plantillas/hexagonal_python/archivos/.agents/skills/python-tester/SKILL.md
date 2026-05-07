---
name: python-tester
description: >
  Complete standards and process for writing tests with pytest in `tests/`,
  for the @tester agent. Activate this skill for any test writing, reviewing,
  or fixing task — even if the user says "write tests for this", "cover these cases"
  or "fix the failing test".
  Covers AAA structure, naming, parameterization, fixtures, mocks, and reporting
  to the Orchestrator. Consult this skill before writing any line of test.
---

# Tester — pytest Best Practices

> **Mantra**: A clear test is an executable specification. If it cannot be understood on its own, it is poorly written.

---

## Philosophy

Tests are **project assets**, not liabilities. A well-written test:

1. **Documents** the expected behavior of the system.
2. **Protects** against future regressions.
3. **Guides** implementation without dictating how to do it.

The Tester does not know how the code will be implemented. They write the tests as the
first user of the system: describing *what* it must do, not *how* to do it.

---

## 1. AAA Structure

Every test follows **Arrange → Act → Assert**:

```python
def test_crear_usuario_con_email_invalido_lanza_value_error():
    # Arrange
    email_invalido = "no-es-un-email"

    # Act + Assert (implicit in pytest.raises)
    with pytest.raises(ValueError, match="Invalid email"):
        Usuario.crear(id=1, nombre="Ana", email_str=email_invalido)
```

---

## 2. Naming

The name of the test IS its documentation. It must answer:
- What function/class is being tested?
- Under what condition?
- What is the expected result?

```python
# ✅ Good — self-descriptive
def test_calcular_descuento_cliente_vip_inactivo_aplica_15_por_ciento(): ...
def test_buscar_usuario_inexistente_retorna_none(): ...
def test_registrar_usuario_con_email_duplicado_lanza_error_dominio(): ...

# ❌ Bad — says nothing
def test_usuario(): ...
def test_ok(): ...
```

---

## 3. Parameterization

Use `@pytest.mark.parametrize` to cover multiple scenarios without repeating code:

```python
@pytest.mark.parametrize("precio,es_vip,dias_inactivo,esperado", [
    (1000.0, True,  100, 850.0),   # Inactive VIP >90 days → 15% off
    (1000.0, True,   30, 1000.0),  # Active VIP → no discount
    (1000.0, False, 100, 1000.0),  # Non-VIP → no discount
    (0.0,    True,  100, 0.0),     # Zero price → returns zero
])
def test_calcular_descuento(precio, es_vip, dias_inactivo, esperado):
    assert calcular_descuento(precio, es_vip, dias_inactivo) == esperado
```

---

## 4. Fixtures

Define fixtures in `conftest.py` to reuse context without repeating code:

```python
# conftest.py
import pytest

@pytest.fixture
def usuario_valido():
    """Returns a user with valid data for domain tests."""
    return {"id": 1, "nombre": "Ana García", "email": "ana@example.com"}

@pytest.fixture
def repositorio_mock():
    """Mock for the RepositorioUsuario port for use case tests."""
    from unittest.mock import MagicMock
    from app.dominio.puertos.repositorio_usuario import RepositorioUsuario
    return MagicMock(spec=RepositorioUsuario)
```

---

## 5. Mocks and Stubs

**Golden rule**: unit tests **never** touch real databases,
external APIs, or the real file system.

```python
# Mock of a port (repository)
def test_registrar_usuario_llama_al_repositorio_guardar(repositorio_mock):
    caso_de_uso = RegistrarUsuario(repositorio=repositorio_mock)
    caso_de_uso.ejecutar(nombre="Ana", email="ana@test.com")

    repositorio_mock.guardar.assert_called_once()
    usuario_guardado = repositorio_mock.guardar.call_args[0][0]
    assert usuario_guardado.nombre == "Ana"

# Mock of an external service with patch
def test_enviar_notificacion_llama_al_servicio_externo():
    with patch("app.infraestructura.adaptadores.notificador.requests.post") as mock_post:
        mock_post.return_value.status_code = 200
        NotificadorHTTP(url="http://fake-api.com").enviar("Mensaje")
        mock_post.assert_called_once()
```

---

## 6. Cases You Must Always Cover

For each functionality indicated in Plan A:

| Type | What to test |
|------|-------------|
| **Happy path** | Correct operation with valid and complete data |
| **Expected error** | Invalid, null, empty, out-of-range inputs |
| **Edge cases** | Extreme values: `0`, `-1`, `""`, `[]` |
| **Exceptions** | That the correct exception is thrown with the correct message |
| **Side effects** | That the correct collaborator was called (mock assert) |

---

## 7. Test Independence

Each test must be able to run alone, in any order, without depending on another:

```python
# ❌ Bad — the second test depends on the state of the first
def test_crear_usuario():
    db.insertar(Usuario(...))

def test_listar_usuarios():
    assert len(db.listar()) == 1  # depends on the previous test

# ✅ Good — each test manages its own state
def test_crear_usuario(db_en_memoria):
    db_en_memoria.insertar(Usuario(...))
    assert db_en_memoria.contar() == 1

def test_listar_usuarios_vacia(db_en_memoria):
    assert db_en_memoria.listar() == []
```

---

## 8. Clarity in Asserts

```python
# ❌ Bad — generic
assert resultado is True

# ✅ Good — specific
assert resultado.status == "activo"
assert resultado.email == "ana@example.com"
assert len(resultado.permisos) == 3

# ✅ With useful error message for when it fails
assert resultado.monto == 850.0, (
    f"Expected 850.0 but got {resultado.monto}. "
    "Verify that the 15% VIP discount is correctly applied."
)
```

---

## 9. Reporting to the Orchestrator

When finished, always report with this template:

```markdown
## Tester Report — Phase 2

**Created tests:** [N]
**Files:**
  - `tests/dominio/test_<module>.py` → [N] tests
  - `tests/aplicacion/test_<use_case>.py` → [N] tests

**Case coverage:**
| Test | What it validates |
|------|-----------|
| `test_descriptive_name` | <case type> |
| ...  | ... |

**Out of scope (according to Plan A):** <what was not tested and why>
```
