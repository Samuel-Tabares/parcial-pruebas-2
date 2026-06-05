import pytest

from recargaya.calculadora import calcular_recarga, MontoFueraDeRango


@pytest.mark.parametrize("monto", [-1, 0, 1, 500, 999])
def test_clase_invalida_por_debajo(monto):
    with pytest.raises(MontoFueraDeRango):
        calcular_recarga(monto)


@pytest.mark.parametrize("monto", [50001, 60000, 100000, 1_000_000])
def test_clase_invalida_por_encima(monto):
    with pytest.raises(MontoFueraDeRango):
        calcular_recarga(monto)


@pytest.mark.parametrize("monto", [1000, 1001, 5000, 9999])
def test_clase_valida_sin_bonificacion(monto):
    resultado = calcular_recarga(monto)
    assert resultado["bono_porcentaje"] == 0
    assert resultado["valor_final"] == monto


@pytest.mark.parametrize("monto", [10000, 10001, 20000, 29999])
def test_clase_valida_bono_diez(monto):
    resultado = calcular_recarga(monto)
    assert resultado["bono_porcentaje"] == 10


@pytest.mark.parametrize("monto", [30000, 30001, 40000, 50000])
def test_clase_valida_bono_veinticinco(monto):
    resultado = calcular_recarga(monto)
    assert resultado["bono_porcentaje"] == 25


@pytest.mark.parametrize(
    "monto, bono_esperado",
    [
        (999, None),
        (1000, 0),
        (1001, 0),
        (9999, 0),
        (10000, 10),
        (10001, 10),
        (29999, 10),
        (30000, 25),
        (30001, 25),
        (50000, 25),
        (50001, None),
    ],
)
def test_valores_limite(monto, bono_esperado):
    if bono_esperado is None:
        with pytest.raises(MontoFueraDeRango):
            calcular_recarga(monto)
    else:
        assert calcular_recarga(monto)["bono_porcentaje"] == bono_esperado


@pytest.mark.parametrize(
    "monto, bono_esperado",
    [
        (9999, 0),
        (10000, 15),
        (29999, 15),
        (30000, 30),
        (50000, 30),
    ],
)
def test_valores_limite_premium(monto, bono_esperado):
    assert calcular_recarga(monto, es_premium=True)["bono_porcentaje"] == bono_esperado
