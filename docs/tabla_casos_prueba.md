# Tabla de casos de prueba — Campo `monto`

Diseño basado en **particion de equivalencia** y **valores limite (BVA)** sobre
el campo `monto` (en pesos colombianos) del modulo `calcular_recarga`.

## Clases de equivalencia

| ID  | Clase                                  | Rango                  | Validez | Bono base | Bono premium |
| --- | -------------------------------------- | ---------------------- | ------- | --------- | ------------ |
| CE1 | Monto invalido por debajo del minimo   | monto < 1000           | Invalida| —         | —            |
| CE2 | Monto valido sin bonificacion          | 1000 <= monto < 10000  | Valida  | 0%        | 0%           |
| CE3 | Monto valido con bonificacion del 10%  | 10000 <= monto < 30000 | Valida  | 10%       | 15%          |
| CE4 | Monto valido con bonificacion del 25%  | 30000 <= monto <= 50000| Valida  | 25%       | 30%          |
| CE5 | Monto invalido por encima del maximo   | monto > 50000          | Invalida| —         | —            |

Un caso representativo por clase:

| ID    | Clase | Entrada (monto, premium) | Resultado esperado            |
| ----- | ----- | ------------------------ | ----------------------------- |
| TC-01 | CE1   | (500, False)             | Excepcion MontoFueraDeRango   |
| TC-02 | CE2   | (5000, False)            | bono=0%, valor_final=5000     |
| TC-03 | CE3   | (20000, False)           | bono=10%, valor_final=22000   |
| TC-04 | CE3   | (20000, True)            | bono=15%, valor_final=23000   |
| TC-05 | CE4   | (40000, False)           | bono=25%, valor_final=50000   |
| TC-06 | CE4   | (40000, True)            | bono=30%, valor_final=52000   |
| TC-07 | CE5   | (60000, False)           | Excepcion MontoFueraDeRango   |

## Valores limite (BVA)

Para cada frontera se prueban los valores **justo antes**, **en la frontera** y
**justo despues**.

| ID    | Frontera           | Entrada (monto) | Esperado                       |
| ----- | ------------------ | --------------- | ------------------------------ |
| BV-01 | Limite inferior -1 | 999             | Excepcion MontoFueraDeRango    |
| BV-02 | Limite inferior    | 1000            | Valido, bono=0%                |
| BV-03 | Limite inferior +1 | 1001            | Valido, bono=0%                |
| BV-04 | Tramo 10% -1       | 9999            | Valido, bono=0%                |
| BV-05 | Tramo 10%          | 10000           | Valido, bono=10%               |
| BV-06 | Tramo 10% +1       | 10001           | Valido, bono=10%               |
| BV-07 | Tramo 25% -1       | 29999           | Valido, bono=10%               |
| BV-08 | Tramo 25%          | 30000           | Valido, bono=25%               |
| BV-09 | Tramo 25% +1       | 30001           | Valido, bono=25%               |
| BV-10 | Limite superior -1 | 49999           | Valido, bono=25%               |
| BV-11 | Limite superior    | 50000           | Valido, bono=25%               |
| BV-12 | Limite superior +1 | 50001           | Excepcion MontoFueraDeRango    |

Cada uno de estos casos esta cubierto por las pruebas parametrizadas en
`tests/test_limites.py`.
