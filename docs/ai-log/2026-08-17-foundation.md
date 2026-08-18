# 2026-08-17/18 — ITERATION-001: calculadora manual de métricas financieras

## Funcionalidades implementadas

- Configuración del proyecto Python con layout `src`, Streamlit como
  dependencia de ejecución y pytest/Ruff como dependencias de desarrollo.
- Lógica financiera en `src/quality_value_tool/metrics.py`: `calculate_pe`
  (con `None` para EPS igual o inferior a cero) y `calculate_dividend_yield`
  (permitiendo dividendo cero), ambas validando el precio y el dividendo con
  `ValueError`.
- Pruebas automatizadas en `tests/test_metrics.py` para los criterios de
  aceptación AC-001, AC-002, AC-003, AC-004, AC-005 y AC-008.
- Interfaz Streamlit en `app.py`, en español, sin fórmulas embebidas.

## Resultado de pytest

10 pruebas superadas en `tests/test_metrics.py`.

## Resultado de Ruff

Sin avisos (`ruff check .`).

## Pruebas manuales realizadas

Ejecución local de `app.py` con Streamlit, comprobando los casos de los
criterios de aceptación (PER ordinario, EPS no significativo, rentabilidad
ordinaria, dividendo cero, precio y dividendo inválidos).

## Problemas encontrados

Ninguno relevante.

## Limitaciones que continúan vigentes

- Datos introducidos manualmente, sin fuentes externas ni proveedores de
  datos (ver ADR-001, pendiente de contenido).
- Sin almacenamiento ni datos históricos.
- Sin comparación entre empresas.
- Sin backtesting.
- Sin integración con IA.
