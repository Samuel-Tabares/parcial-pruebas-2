MONTO_MINIMO = 1000
MONTO_MAXIMO = 50000


class MontoFueraDeRango(ValueError):
    pass


def calcular_recarga(monto):
    if monto < MONTO_MINIMO or monto > MONTO_MAXIMO:
        raise MontoFueraDeRango(
            f"el monto debe estar entre {MONTO_MINIMO} y {MONTO_MAXIMO}"
        )
    if monto >= 30000:
        bono = 25
    elif monto >= 10000:
        bono = 10
    else:
        bono = 0
    valor_bono = monto * bono // 100
    return {
        "monto": monto,
        "bono_porcentaje": bono,
        "valor_bono": valor_bono,
        "valor_final": monto + valor_bono,
    }
