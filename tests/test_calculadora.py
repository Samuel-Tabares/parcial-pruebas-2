import pytest

from recargaya.calculadora import calcular_recarga


def test_rechaza_monto_menor_al_minimo():
    with pytest.raises(ValueError):
        calcular_recarga(999)


def test_rechaza_monto_mayor_al_maximo():
    with pytest.raises(ValueError):
        calcular_recarga(50001)
