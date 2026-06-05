MONTO_MINIMO = 1000
MONTO_MAXIMO = 50000

TRAMOS_BONIFICACION = (
    (30000, 25),
    (10000, 10),
)


class MontoFueraDeRango(ValueError):
    pass


def _bono_por_monto(monto):
    for umbral, porcentaje in TRAMOS_BONIFICACION:
        if monto >= umbral:
            return porcentaje
    return 0


def calcular_recarga(monto, es_premium=False):
    if monto < MONTO_MINIMO or monto > MONTO_MAXIMO:
        raise MontoFueraDeRango(
            f"el monto debe estar entre {MONTO_MINIMO} y {MONTO_MAXIMO}"
        )
    bono = _bono_por_monto(monto)
    if es_premium:
        bono += 5
    print("bono total:", bono)
    valor_bono = monto * bono // 100
    return {
        "monto": monto,
        "bono_porcentaje": bono,
        "valor_bono": valor_bono,
        "valor_final": monto + valor_bono,
    }
