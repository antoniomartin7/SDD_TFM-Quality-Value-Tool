"""Logica financiera: PER y rentabilidad por dividendo (sin dependencias de Streamlit)."""


def calculate_pe(price: float, eps: float) -> float | None:
    """PER = precio / EPS. Devuelve None si el EPS no es positivo (no significativo)."""
    if price <= 0:
        raise ValueError("El precio debe ser mayor que cero.")
    if eps <= 0:
        return None
    return price / eps


def calculate_dividend_yield(price: float, dividend: float) -> float:
    """Rentabilidad por dividendo = dividendo anual / precio, en formato decimal."""
    if price <= 0:
        raise ValueError("El precio debe ser mayor que cero.")
    if dividend < 0:
        raise ValueError("El dividendo no puede ser negativo.")
    return dividend / price
