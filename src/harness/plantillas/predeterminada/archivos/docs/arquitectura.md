# Arquitectura Base del Sistema

Este documento define la estructura central del proyecto. El agente `@leader` DEBE basarse estrictamente en este modelo para diseñar cualquier nueva característica (feature).

## 1. Patrón Arquitectónico Predefinido
El proyecto utiliza una **Arquitectura en Capas (Layered Architecture)** para garantizar la separación de responsabilidades. Toda nueva feature debe dividirse en los siguientes componentes:

*   **Capa de Presentación / Interfaces:** Puntos de entrada (Rutas de API, comandos CLI o controladores). Solo manejan la entrada y salida de datos. No contienen lógica compleja.
*   **Capa de Lógica de Negocio (Servicios):** El corazón de la aplicación. Aquí viven las reglas del negocio, validaciones y orquestación.
*   **Capa de Acceso a Datos (Repositorios / Modelos):** Se encarga de la persistencia, lectura de bases de datos, consumo de APIs externas o manipulación de archivos estáticos.

## 2. Estructura de Directorios
El código de producción vivirá en `app/` y las pruebas en `tests/`. El `@leader` debe diseñar los planos respetando esta jerarquía:
```text
app/
├── api/cli/web/        # Puntos de entrada (Rutas, Endpoints)
├── core/               # Lógica de negocio (Servicios, Casos de uso, Utilidades)
├── data/               # Modelos de datos, repositorios, conexión a BD/Archivos
└── config/             # Configuraciones estáticas y variables de entorno

tests/
├── unit/               # Pruebas de funciones o clases aisladas
└── integration/        # Pruebas de flujo completo