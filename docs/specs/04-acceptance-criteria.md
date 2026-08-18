# Criterios de aceptación

## AC-001: PER ordinario

Dado un precio de 100 y un EPS de 5, el PER debe ser 20.

## AC-002: EPS no positivo

Dado un EPS igual o inferior a cero, el PER debe indicarse como no significativo.

## AC-003: Rentabilidad por dividendo

Dado un precio de 100 y un dividendo anual de 3, el resultado interno debe ser
0,03 y la interfaz debe mostrar 3,00 %.

## AC-004: Precio no válido

Un precio igual o inferior a cero debe producir un error de validación
comprensible.

## AC-005: Dividendo no válido

Un dividendo negativo debe producir un error de validación.

## AC-006: Separación de responsabilidades

Las fórmulas financieras no deben estar implementadas dentro de app.py.

## AC-007: Pruebas

Todas las pruebas deben finalizar correctamente mediante pytest.

## AC-008: Dividendo cero

Dado un precio de 100 y un dividendo anual de 0, el resultado interno debe ser
0 y la interfaz debe mostrar 0,00 %.

## AC-009: Presentación del PER no significativo

Dado un precio válido y un EPS igual o inferior a cero, la interfaz debe mostrar:
"PER no significativo (EPS igual o inferior a cero)".

## AC-010: Formato de presentación

El PER y la rentabilidad por dividendo deben mostrarse con dos decimales.
Los mensajes de la interfaz deben estar en español.