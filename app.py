"""Interfaz Streamlit de la calculadora manual de metricas (ITERATION-001).

No contiene formulas financieras: delega el calculo en quality_value_tool.metrics.
"""

import streamlit as st

from quality_value_tool.metrics import calculate_dividend_yield, calculate_pe

st.title("Calculadora manual de metricas financieras")

with st.form("metrics_form"):
    price = st.number_input("Precio por accion", value=0.0, step=0.01, format="%.2f")
    eps = st.number_input("Beneficio por accion (EPS)", value=0.0, step=0.01, format="%.2f")
    dividend = st.number_input(
        "Dividendo anual por accion", value=0.0, step=0.01, format="%.2f"
    )
    submitted = st.form_submit_button("Calcular")

if submitted:
    st.subheader("Resultados")

    try:
        pe = calculate_pe(price, eps)
    except ValueError as error:
        st.error(str(error))
    else:
        if pe is None:
            st.write("PER no significativo (EPS igual o inferior a cero)")
        else:
            st.write(f"PER: {pe:.2f} veces")

    try:
        dividend_yield = calculate_dividend_yield(price, dividend)
    except ValueError as error:
        st.error(str(error))
    else:
        st.write(f"Rentabilidad por dividendo: {dividend_yield * 100:.2f} %")
