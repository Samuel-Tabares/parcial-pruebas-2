MONTO_MINIMO = 1000
MONTO_MAXIMO = 50000
BONO_PREMIUM = 5

TRAMOS_BONIFICACION = (
    (30000, 25),
    (10000, 10),
)


class MontoFueraDeRango(ValueError):
    pass


def _validar_monto(monto):
    if monto < MONTO_MINIMO or monto > MONTO_MAXIMO:
        raise MontoFueraDeRango(
            f"el monto debe estar entre {MONTO_MINIMO} y {MONTO_MAXIMO}"
        )


def _bono_por_monto(monto):
    for umbral, porcentaje in TRAMOS_BONIFICACION:
        if monto >= umbral:
            return porcentaje
    return 0


def _aplicar_premium(bono_base, es_premium):
    if es_premium and bono_base > 0:
        return bono_base + BONO_PREMIUM
    return bono_base


def calcular_recarga(monto, es_premium=False):
    _validar_monto(monto)
    bono = _aplicar_premium(_bono_por_monto(monto), es_premium)
    valor_bono = monto * bono // 100
    return {
        "monto": monto,
        "es_premium": es_premium,
        "bono_porcentaje": bono,
        "valor_bono": valor_bono,
        "valor_final": monto + valor_bono,
    }
