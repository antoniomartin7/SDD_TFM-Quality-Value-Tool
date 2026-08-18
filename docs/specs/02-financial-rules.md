# Reglas financieras

## PER

Fórmula:

PER = precio por acción / EPS

Reglas:

- El precio debe ser mayor que cero.
- Si el EPS es cero o negativo, el PER se considerará no significativo.
- El cálculo se realizará sin redondear.
- La interfaz mostrará el resultado con dos decimales.

## Rentabilidad por dividendo

Fórmula:

Rentabilidad = dividendo anual por acción / precio por acción

Reglas:

- El precio debe ser mayor que cero.
- El dividendo no puede ser negativo.
- La lógica devolverá el resultado en formato decimal.
- La interfaz lo mostrará como porcentaje, con dos decimales.

Ejemplo:

Un dividendo de 3 euros y un precio de 100 euros producen 0,03, que se muestra
como 3,00 %.

## Convenciones

- El dividendo utilizado será el dividendo anual por acción.
- No se aplicarán impuestos, retenciones ni comisiones.
- Las métricas son informativas y no constituyen una recomendación.

## Tratamiento de resultados y errores

- Un precio igual o inferior a cero producirá un error de validación.
- Un dividendo negativo producirá un error de validación.
- Un EPS igual o inferior a cero no se considera un error de entrada.
  En ese caso, el PER se considerará no significativo.
- Un dividendo igual a cero es válido y produce una rentabilidad del 0 %.