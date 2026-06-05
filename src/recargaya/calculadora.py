MONTO_MINIMO = 1000
MONTO_MAXIMO = 50000


class MontoFueraDeRango(ValueError):
    pass


def calcular_recarga(monto):
    if monto < MONTO_MINIMO or monto > MONTO_MAXIMO:
        raise MontoFueraDeRango(
            f"el monto debe estar entre {MONTO_MINIMO} y {MONTO_MAXIMO}"
        )
    return {
        "monto": monto,
        "bono_porcentaje": 0,
        "valor_bono": 0,
        "valor_final": monto,
    }
