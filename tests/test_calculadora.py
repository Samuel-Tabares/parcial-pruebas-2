import pytest

from recargaya.calculadora import calcular_recarga


def test_rechaza_monto_menor_al_minimo():
    with pytest.raises(ValueError):
        calcular_recarga(999)


def test_rechaza_monto_mayor_al_maximo():
    with pytest.raises(ValueError):
        calcular_recarga(50001)


def test_monto_valido_bajo_no_genera_bonificacion():
    resultado = calcular_recarga(5000)
    assert resultado["bono_porcentaje"] == 0
    assert resultado["valor_final"] == 5000


def test_bonificacion_diez_porciento_desde_diez_mil():
    resultado = calcular_recarga(10000)
    assert resultado["bono_porcentaje"] == 10
    assert resultado["valor_bono"] == 1000
    assert resultado["valor_final"] == 11000


def test_bonificacion_veinticinco_porciento_desde_treinta_mil():
    resultado = calcular_recarga(30000)
    assert resultado["bono_porcentaje"] == 25
    assert resultado["valor_bono"] == 7500
    assert resultado["valor_final"] == 37500
