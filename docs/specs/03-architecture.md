# Arquitectura inicial

## Componentes

### Interfaz

Archivo: app.py

Responsabilidades:

- Recoger los valores introducidos.
- Llamar a la lógica financiera.
- Mostrar resultados y errores.

La interfaz no contendrá fórmulas financieras.

### Dominio financiero

Archivo: src/quality_value_tool/metrics.py

Responsabilidades:

- Calcular el PER.
- Calcular la rentabilidad por dividendo.
- Validar los parámetros de las fórmulas.

No dependerá de Streamlit.

### Pruebas

Archivo: tests/test_metrics.py

Responsabilidades:

- Verificar casos normales.
- Verificar valores límite.
- Verificar entradas no válidas.

## Flujo

Usuario → Streamlit → funciones financieras → resultado → Streamlit

## Dependencias iniciales

- streamlit
- pytest
- ruff

## Contratos del dominio financiero

### Cálculo del PER

- Recibe precio por acción y EPS.
- Devuelve un número cuando el PER es significativo.
- Devuelve None cuando el EPS es igual o inferior a cero.
- Produce ValueError cuando el precio es igual o inferior a cero.

### Cálculo de la rentabilidad por dividendo

- Recibe precio y dividendo anual por acción.
- Devuelve la rentabilidad en formato decimal.
- Produce ValueError cuando el precio es igual o inferior a cero.
- Produce ValueError cuando el dividendo es negativo.

La interfaz será responsable de transformar estos resultados en mensajes
comprensibles para el usuario.