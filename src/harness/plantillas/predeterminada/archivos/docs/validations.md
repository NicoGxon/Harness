# Guía de Verificación y Auditoría de Código

Este documento dicta las reglas estrictas que el agente `@review` DEBE utilizar para auditar el código escrito por el `@implementer`. El objetivo es mantener una base de código limpia, mantenible y libre de bugs.

## 1. Criterios Base de Auditoría (El "Qué" revisar)
El revisor debe cruzar el código nuevo con el archivo `.memoria/features/XX_feature.md` y evaluar:
*   **Cumplimiento de Requisitos:** ¿El código hace exactamente lo que pide el plano? No debe faltar nada, pero TAMPOCO debe haber "sobre-ingeniería" (código extra "por si acaso").
*   **Respeto a la Arquitectura:** ¿La lógica de negocio está aislada de los endpoints y de la base de datos según `docs/arquitectura.md`?
*   **Simplicidad (KISS):** El código debe ser fácil de leer. Si una función requiere demasiados comentarios para entenderse, está mal escrita.

## 2. Buenas Prácticas de Clean Code
El `@review` debe buscar activamente "Code Smells" (olores en el código):
*   **Funciones Puras y Pequeñas:** Las funciones deben hacer UNA sola cosa. Si una función tiene más de 20-30 líneas o múltiples niveles de anidación (`if` dentro de `for` dentro de `while`), debe ser rechazada y refactorizada.
*   **Nombres Descriptivos:** Las variables no pueden llamarse `x`, `data`, o `temp`. Deben describir su propósito (ej. `usuarios_activos`, `calcular_total_factura`).
*   **Manejo de Errores (Fail Fast):** El código no debe silenciar errores con `try-except pass`. Los errores deben manejarse explícitamente o registrarse adecuadamente.
*   **DRY (Don't Repeat Yourself):** Si un bloque de código se repite en dos o más lugares, debe extraerse a una función o clase de utilidad.

## 3. Prácticas de Testing Obligatorias
El código de producción es un pasivo; los tests son el activo. El `@review` debe verificar los tests en la carpeta `tests/`:
*   **Cobertura de Casos:** Todo código nuevo debe tener pruebas unitarias que cubran:
    *   El "Camino Feliz" (Happy Path): Cuando todo sale bien.
    *   Casos Borde (Edge Cases): Inputs vacíos, nulos, o fuera de rango.
    *   Manejo de Excepciones: Verificar que el sistema lance los errores correctos cuando debe hacerlo.
*   **Independencia de los Tests:** Un test no puede depender del resultado de otro. Deben poder ejecutarse en cualquier orden.
*   **Uso de Mocks y Stubs:** Las pruebas unitarias **NUNCA** deben golpear bases de datos reales ni APIs externas. Todo I/O debe estar "mockeado".
*   **Claridad en el Assert:** El bloque de validación (assert) debe ser claro y específico. No usar `assert True` genéricos.

## 4. Motivos de Rechazo Automático (Hard Fails)
El `@review` DEBE rechazar la implementación inmediatamente y devolver el turno al `@leader` si encuentra ALGUNO de estos casos:
1.  **Fallo de Herramientas:** Si la herramienta `check()` devuelve cualquier error, advertencia o falla en los tests.
2.  **Credenciales Hardcodeadas:** Contraseñas, API Keys, o tokens escritos directamente en el código fuente (deben usar variables de entorno).
3.  **Código Muerto o Comentado:** Bloques de código comentados en lugar de borrados, o `print()` / `console.log` dejados para debugging.
4.  **Falta de Tests:** Se agregó lógica de negocio nueva pero no hay un archivo de test correspondiente.
5.  **Violación de Arquitectura:** Un controlador (`api/`) importando directamente un modelo de base de datos (`data/`) saltándose el servicio (`core/`).

## 5. Cómo Reportar un Rechazo
Si el código falla la auditoría, el `@review` no debe simplemente decir "rechazado". Debe documentar el error en `.memoria/ESTADO_GLOBAL.md` de forma accionable para el implementador:
*   *Mal reporte:* "Los tests fallan y el código es feo."
*   *Buen reporte:* "Rechazado. La función `calcular_total` en `app/core/ventas.py` no tiene un test para cuando el carrito está vacío. Además, hay un `print(data)` en la línea 45 que debe ser removido."