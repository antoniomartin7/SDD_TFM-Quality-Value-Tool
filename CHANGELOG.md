# Changelog

## ITERATION-001 — Calculadora manual (2026-08-18)

### Añadido

- Configuración inicial del proyecto (`pyproject.toml`) con layout `src`,
  Streamlit como dependencia de ejecución y pytest/Ruff como dependencias de
  desarrollo.
- `src/quality_value_tool/metrics.py`: cálculo del PER (`calculate_pe`) y de
  la rentabilidad por dividendo (`calculate_dividend_yield`), con validación
  de precio y dividendo.
- `tests/test_metrics.py`: pruebas para los criterios de aceptación AC-001,
  AC-002, AC-003, AC-004, AC-005 y AC-008.
- `app.py`: interfaz Streamlit en español para introducir precio, EPS y
  dividendo anual por acción, y mostrar los resultados y errores de
  validación.

### Resultados de verificación

- pytest: 10 pruebas superadas.
- Ruff: sin avisos.
- Prueba manual de `app.py` realizada con Streamlit.

### Limitaciones vigentes

- Datos introducidos manualmente, sin fuentes externas.
- Sin almacenamiento ni datos históricos.
- Sin comparación entre empresas ni backtesting.
- Sin integración con IA.
