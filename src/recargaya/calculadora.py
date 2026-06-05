def calcular_recarga(monto):
    if monto < 1000 or monto > 50000:
        raise ValueError("monto invalido")
