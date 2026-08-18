# ITERATION-001: Calculadora manual

Estado: completada

## Objetivo

Construir el primer flujo completo y funcional de la aplicación.

## Tareas

- [x] Revisar y aprobar las especificaciones.
- [x] Crear el paquete Python.
- [x] Implementar el cálculo del PER.
- [x] Implementar la rentabilidad por dividendo.
- [x] Crear las pruebas.
- [x] Crear la interfaz Streamlit.
- [x] Ejecutar pytest.
- [x] Ejecutar ruff.
- [x] Realizar una prueba manual.
- [x] Actualizar PROJECT_CONTEXT.md.
- [x] Actualizar CHANGELOG.md.

## Definición de terminado

La iteración estará terminada cuando:

- La aplicación funcione localmente.
- Se cumplan los criterios de aceptación.
- Las pruebas sean correctas.
- No existan errores de Ruff.
- La documentación refleje el resultado real.

## Resultado

- `src/quality_value_tool/metrics.py` implementa `calculate_pe` y
  `calculate_dividend_yield` según los contratos acordados (AC-001 a AC-005,
  AC-008).
- `app.py` implementa la interfaz Streamlit en español, sin fórmulas
  embebidas, mostrando el PER con dos decimales y unidad "veces", el mensaje
  "PER no significativo (EPS igual o inferior a cero)" cuando corresponde, y
  la rentabilidad por dividendo como porcentaje con dos decimales (AC-006,
  AC-009, AC-010).
- pytest: 10 pruebas superadas en `tests/test_metrics.py`.
- Ruff: sin avisos (`ruff check .`).
- Prueba manual de `app.py` ejecutada con Streamlit, confirmando el
  comportamiento esperado para los casos cubiertos por los criterios de
  aceptación.
- Todos los criterios de aceptación (AC-001 a AC-010) se cumplen.

## Problemas encontrados

Ninguno relevante durante la implementación.

## Aprendizajes

- Separar la validación (`ValueError`) del caso "no significativo" (`None`)
  en `calculate_pe` mantiene la lógica financiera clara y facilita las
  pruebas.
- Acordar antes del código el contrato de retorno de las funciones (tipos de
  error, valores especiales, formato de presentación) evitó ambigüedades
  durante la implementación.
