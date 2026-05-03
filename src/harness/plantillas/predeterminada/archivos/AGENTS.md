# AGENTS.md — Mapa de navegación para agentes de IA

> Este archivo es el **punto de entrada** para cualquier agente que trabaje en este
> repositorio. NO es una biblia de reglas: es un **mapa**. Lee solo lo que
> necesites cuando lo necesites (divulgación progresiva).

---

## 1. Antes de empezar (obligatorio)

1. **Valida tu entorno**: Ejecuta la herramienta `init()`. Si falla, no toques el código; reporta el error y detente.
2. **Consulta el estado**: Lee `.memoria/ESTADO_GLOBAL.md` para entender en qué quedó la última sesión.
3. **Busca trabajo**: Usa `get_pending()` para ver las tareas disponibles en el backlog.

## 2. Mapa del repositorio

| Archivo / carpeta            | Qué contiene                                              | Cuándo leerlo |
|------------------------------|-----------------------------------------------------------|---------------|
| `backlog.json`               | Lista de tareas (USAR TOOLS PARA MODIFICAR)               | Solo lectura para contexto |
| `.memoria/ESTADO_GLOBAL.md`  | Estado de la sesión actual                                | Siempre, al empezar |
| `.memoria/historico.jsonl`   | Bitácora append-only de sesiones anteriores               | Si necesitas contexto histórico |
| `docs/`                      | Arquitectura, convenciones y verificación                 | Antes de implementar / verificar |
| `.opencode/tools/`           | Definición de herramientas personalizadas                 | Para entender qué podés hacer |

## 3. Herramientas del Proyecto (Tools)

Utiliza estas herramientas en lugar de manipular archivos JSON o ejecutar scripts de bash manualmente:

| Herramienta | Parámetros | Propósito |
|-------------|------------|-----------|
| `init()` | Ninguno | Valida Python y la existencia de archivos críticos. |
| `get_pending()` | Ninguno | Lista todas las features con estado `pending`. |
| `add_feature()` | `name`, `title`, `description`, `acceptance` (array) | Crea una nueva tarea con ID autoincremental. |
| `backlog()` | `id`, `status` (`in_progress`, `review`, `done`) | Cambia el estado de una tarea existente. |
| `check()` | Ninguno | Valida sintaxis Python e integridad general (OBLIGATORIO). |
| `historico()` | `id`, `tarea`, `detalle`, `archivo`, `estado` | Guarda el registro inmutable de tu avance. |

## 4. Cómo elegir y ejecutar una tarea

```
1. get_pending() -> Elige el ID más bajo disponible.
2. backlog({id: "XX", status: "in_progress"}) -> Reclama la tarea.
3. Diseña el plano en .memoria/features/XX_nombre.md.
4. Implementa el código en app/ y tests en tests/.
5. check() -> Verifica que todo esté perfecto.
```

## 5. Cierre de sesión (lifecycle)

Antes de terminar, debés cumplir este orden:

1. `check()` -> Todo debe estar en verde.
2. Si terminaste la tarea: 
   - `backlog({id: "XX", status: "done"})`.
   - `historico({id: "XX", tarea: "...", ...})`.
3. Actualiza `.memoria/ESTADO_GLOBAL.md` con el resumen del turno.
4. Limpia archivos temporales y `print()` de debug.

## 6. Si te bloqueas

- Relee la sección relevante de `docs/`.
- Si la herramienta no hace lo que esperas, **no inventes un workaround**:
  documenta el bloqueo en `.memoria/current.md` y para la sesión.