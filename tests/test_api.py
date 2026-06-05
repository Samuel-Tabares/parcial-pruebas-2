import pytest
from fastapi.testclient import TestClient

from recargaya.api import app


@pytest.fixture
def cliente():
    return TestClient(app)


def test_health(cliente):
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.json() == {"status": "ok"}


def test_recarga_sin_bonificacion(cliente):
    respuesta = cliente.post("/recargas", json={"monto": 5000})
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["bono_porcentaje"] == 0
    assert cuerpo["valor_final"] == 5000


def test_recarga_con_bono_diez(cliente):
    respuesta = cliente.post("/recargas", json={"monto": 10000})
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["bono_porcentaje"] == 10
    assert cuerpo["valor_final"] == 11000


def test_recarga_premium_con_bono(cliente):
    respuesta = cliente.post("/recargas", json={"monto": 30000, "es_premium": True})
    assert respuesta.status_code == 200
    cuerpo = respuesta.json()
    assert cuerpo["bono_porcentaje"] == 30
    assert cuerpo["valor_final"] == 39000


def test_recarga_monto_invalido_responde_422(cliente):
    respuesta = cliente.post("/recargas", json={"monto": 500})
    assert respuesta.status_code == 422


def test_recarga_monto_excesivo_responde_422(cliente):
    respuesta = cliente.post("/recargas", json={"monto": 60000})
    assert respuesta.status_code == 422
