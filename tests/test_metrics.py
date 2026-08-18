"""Pruebas de la logica financiera (ver docs/specs/04-acceptance-criteria.md)."""

import pytest

from quality_value_tool.metrics import calculate_dividend_yield, calculate_pe


# AC-001: PER ordinario -> precio 100, EPS 5 produce un PER de 20.
def test_calculate_pe_ordinary_case():
    assert calculate_pe(price=100, eps=5) == 20


# AC-002: EPS no positivo -> el PER no es significativo y se devuelve None.
@pytest.mark.parametrize("eps", [0, -5])
def test_calculate_pe_non_positive_eps_returns_none(eps):
    assert calculate_pe(price=100, eps=eps) is None


# AC-004: precio igual o inferior a cero -> error de validacion (ValueError).
@pytest.mark.parametrize("price", [0, -10])
def test_calculate_pe_invalid_price_raises_value_error(price):
    with pytest.raises(ValueError):
        calculate_pe(price=price, eps=5)


# AC-003: precio 100 y dividendo 3 producen una rentabilidad de 0.03.
def test_calculate_dividend_yield_ordinary_case():
    assert calculate_dividend_yield(price=100, dividend=3) == pytest.approx(0.03)


# AC-008: dividendo cero es valido y produce una rentabilidad de 0.
def test_calculate_dividend_yield_zero_dividend():
    assert calculate_dividend_yield(price=100, dividend=0) == 0


# AC-004: precio igual o inferior a cero -> error de validacion (ValueError).
@pytest.mark.parametrize("price", [0, -10])
def test_calculate_dividend_yield_invalid_price_raises_value_error(price):
    with pytest.raises(ValueError):
        calculate_dividend_yield(price=price, dividend=3)


# AC-005: dividendo negativo -> error de validacion (ValueError).
def test_calculate_dividend_yield_negative_dividend_raises_value_error():
    with pytest.raises(ValueError):
        calculate_dividend_yield(price=100, dividend=-1)
