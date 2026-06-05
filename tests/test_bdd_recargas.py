import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from recargaya.calculadora import calcular_recarga, MontoFueraDeRango


scenarios("recargas.feature")


@pytest.fixture
def contexto():
    return {"monto": None, "es_premium": False, "resultado": None, "error": None}


@given(parsers.parse("un monto de {monto:d} pesos"))
def fijar_monto(contexto, monto):
    contexto["monto"] = monto


@given("el usuario es premium")
def usuario_premium(contexto):
    contexto["es_premium"] = True


@when("se procesa la recarga")
def procesar(contexto):
    try:
        contexto["resultado"] = calcular_recarga(
            contexto["monto"], es_premium=contexto["es_premium"]
        )
    except MontoFueraDeRango as exc:
        contexto["error"] = exc


@then("la recarga es rechazada")
def recarga_rechazada(contexto):
    assert contexto["resultado"] is None
    assert isinstance(contexto["error"], MontoFueraDeRango)


@then(parsers.parse("la bonificacion aplicada es {bono:d} por ciento"))
def verificar_bono(contexto, bono):
    assert contexto["error"] is None
    assert contexto["resultado"]["bono_porcentaje"] == bono


@then(parsers.parse("el valor final es {valor_final:d} pesos"))
def verificar_valor_final(contexto, valor_final):
    assert contexto["error"] is None
    assert contexto["resultado"]["valor_final"] == valor_final
