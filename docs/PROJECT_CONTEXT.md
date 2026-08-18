# Contexto actual del proyecto

Última actualización: 2026-08-18

## Estado

ITERATION-001 completada.

## Iteración activa

ITERATION-001: calculadora manual de métricas financieras (finalizada).

## Objetivo actual

Se ha construido una aplicación Streamlit (`app.py`) que permite introducir
manualmente:

- Precio por acción.
- Beneficio por acción o EPS.
- Dividendo anual por acción.

La aplicación calcula, mediante `src/quality_value_tool/metrics.py`:

- PER (`calculate_pe`), con `None` cuando el EPS es igual o inferior a cero.
- Rentabilidad por dividendo (`calculate_dividend_yield`), permitiendo dividendo
  cero.

## Resultado de la verificación

- pytest: 10 pruebas superadas (`tests/test_metrics.py`).
- Ruff: sin avisos.
- Prueba manual de `app.py` con Streamlit: comportamiento correcto para los
  casos de los criterios de aceptación (PER ordinario, EPS no significativo,
  rentabilidad ordinaria, dividendo cero, precio y dividendo inválidos).

## Decisiones vigentes

- La lógica financiera está separada de Streamlit (`metrics.py` no depende de
  Streamlit; `app.py` no contiene fórmulas).
- Las fórmulas tienen pruebas automatizadas.
- No se utilizan todavía APIs externas.
- No se proporcionan recomendaciones de compra o venta.

## Limitaciones actuales

- Datos introducidos manualmente.
- Sin almacenamiento.
- Sin datos históricos.
- Sin comparación entre empresas.
- Sin backtesting.
- Sin integración con IA.

## Próximo paso

Definir el alcance de la siguiente iteración.