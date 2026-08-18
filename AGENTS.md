# Instrucciones para agentes de IA

## Objetivo del proyecto

Desarrollar una herramienta educativa de análisis fundamental y value investing
que permita calcular, interpretar y comparar métricas financieras.

La herramienta no proporcionará recomendaciones personalizadas de inversión.

## Fuentes de verdad

Antes de modificar código, se deben consultar:

1. docs/PROJECT_CONTEXT.md
2. docs/specs/
3. docs/decisions/
4. docs/iterations/

Si existe una contradicción entre código y especificaciones, debe comunicarse
antes de continuar.

## Forma de trabajar

- Implementar solamente el alcance de la iteración activa.
- No inventar requisitos ni reglas financieras.
- Proponer cambios en las especificaciones antes de implementarlos.
- Separar la lógica financiera de la interfaz.
- Añadir pruebas para toda fórmula financiera.
- Ejecutar pytest y ruff antes de considerar terminada una tarea.
- No modificar pruebas únicamente para ocultar un error.
- Documentar las decisiones relevantes.
- No introducir credenciales, claves o secretos en el repositorio.

## Tecnología inicial

- Python
- Streamlit
- pytest
- Ruff
- Git y GitHub

## Principios financieros

- Las fórmulas deben indicar claramente sus unidades y convenciones.
- El redondeo se realizará únicamente en la presentación.
- Los datos no válidos o las métricas no significativas deben mostrarse
  explícitamente.
- Cada dato obtenido externamente deberá registrar fuente y fecha.