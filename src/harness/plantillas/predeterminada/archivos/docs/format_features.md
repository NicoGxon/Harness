# Feature [ID]: [Nombre de la Feature]

## Metadatos
- **Estado:** [pending | in_progress | review | done]
- **Fecha de Creación:** [YYYY-MM-DD]
- **Fecha de Cierre:** [YYYY-MM-DD o N/A]

---

## 1. Definición y Requisitos (Llenado por @leader)
- **Descripción:** [Qué hace exactamente esta feature y cuál es su objetivo en el sistema]
- **Criterios de Aceptación:**
  - [ ] [Condición 1 que debe cumplir el check() o el tester]
  - [ ] [Condición 2]

## 2. Diseño Técnico Propuesto (Llenado por @leader)
- **Capa/Arquitectura:** [Dónde encaja esto según docs/arquitectura.md]
- **Archivos previstos a crear/modificar:** 
  - `app/...`
  - `tests/...`
- **Plan de Acción:** [Breve resumen de cómo se debería abordar la lógica]

---

## 3. Registro de Implementación (Actualizado al finalizar)
*Esta sección detalla la realidad del código una vez programado.*

### Entidades y Funciones
*(Detallar cada función o clase creada/modificada)*
- **Archivo:** `app/ruta/archivo.ext`
  - **`nombre_funcion(param1: tipo, param2: tipo) -> tipo_retorno`**
    - **Responsabilidad:** [Qué hace internamente]
    - **Integración/Dependencias:** [A quién llama o quién depende de ella]
    - **Cambios exactos:** [Si fue modificada, qué lógica cambió]

### Verificación y Pruebas
- **Archivos de test afectados:** [Ruta de los tests]
- **Casos de prueba cubiertos:** 
  - [Ej: Flujo feliz de creación de usuario]
  - [Ej: Manejo de error si la base de datos no responde]
- **Resultado de scripts:** [Ej: check.sh pasó exitosamente con 100% coverage]

## 4. Bitácora de Decisiones y Bloqueos
- **Decisiones Técnicas:** [Ej: "Se decidió usar SQLite en memoria en lugar de mocks complejos para los tests porque..."]
- **Problemas Encontrados:** [Ej: "Hubo un conflicto de dependencias circulares entre X y Y. Se resolvió moviendo la interfaz Z a un archivo core."]