---
name: python-implementer
description: >
  Convenciones de código Python y testing para el agente @implementer.
  Activá esta skill siempre que vayas a escribir, modificar o refactorizar 
  código en app/ o tests/. Contiene el estándar de calidad del proyecto.
---

# Implementer — Convenciones de Código y Testing

> **Regla de oro**: El código dice *qué*, los comentarios dicen *por qué*.

Como `@implementer`, tu trabajo es materializar los planos del `@leader` escribiendo código limpio, modular y completamente testeado. No programés a lo loco; seguí la arquitectura.

---

## 1. Estilo y Tipado

El uso de *type hints* es **OBLIGATORIO** en todas las funciones. Escribí nombres descriptivos; nada de `x`, `temp`, `data`.

```python
# ❌ Pésimo
def procesar(x):
    return x * 1.21

# ✅ Fantástico
def aplicar_impuestos_venta(monto: float) -> float:
    """Calcula el total con IVA para la capa de servicios."""
    return monto * 1.21
```

## 2. Manejo de Errores y Recursos

- Capturá excepciones específicas. Nunca silencies errores con un `except Exception: pass`.
- Usá `with` para manejar recursos (archivos, conexiones).

```python
try:
    with open("datos.csv", "r") as f:
        datos = f.read()
except FileNotFoundError as e:
    logger.error("No encontré el archivo: %s", e)
    raise
```

## 3. Prácticas de Testing Obligatorias

El código es un pasivo, los tests son un activo. Tenés que escribir pruebas para todo lo que hagas.
- Usá `pytest`.
- **Casos a cubrir**: Camino feliz, casos borde y manejo de excepciones.
- **No acoples**: Mockeá todas las conexiones a base de datos o APIs externas en los tests unitarios.

```python
@pytest.mark.parametrize("monto,esperado", [(100.0, 121.0), (0.0, 0.0)])
def test_aplicar_impuestos_venta(monto, esperado):
    assert aplicar_impuestos_venta(monto) == esperado
```

## 4. Logging — Nunca `print()`

El uso de `print()` está PROHIBIDO en `app/`. Usá la librería `logging`.

```python
import logging
logger = logging.getLogger(__name__)

# En vez de print("Iniciando")
logger.info("Iniciando proceso de venta")
```

## 5. Reglas Inquebrantables

- Respetá las capas: un controlador `api/` no debe consultar un modelo de base de datos `data/` directamente. Tiene que pasar por el servicio `core/`.
- Hacé funciones pequeñas y puras. Si anidás más de 3 niveles de condicionales, refactorizá.
- Validá tu trabajo con `check()` antes de devolverle el control al `@leader` o mandarlo al `@review`.
