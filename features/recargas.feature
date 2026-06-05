# language: es
Característica: Cálculo del valor final de recargas de celular
  Como operador de RecargaYa SAS
  Quiero validar el monto y aplicar las reglas de bonificación
  Para entregar el valor final correcto al cliente

  Escenario: Rechazo de recarga por debajo del mínimo
    Dado un monto de 500 pesos
    Cuando se procesa la recarga
    Entonces la recarga es rechazada

  Escenario: Rechazo de recarga por encima del máximo
    Dado un monto de 60000 pesos
    Cuando se procesa la recarga
    Entonces la recarga es rechazada

  Escenario: Recarga sin bonificación para monto válido bajo
    Dado un monto de 5000 pesos
    Cuando se procesa la recarga
    Entonces la bonificacion aplicada es 0 por ciento
    Y el valor final es 5000 pesos

  Escenario: Usuario premium con bonificación base recibe 5 puntos adicionales
    Dado un monto de 15000 pesos
    Y el usuario es premium
    Cuando se procesa la recarga
    Entonces la bonificacion aplicada es 15 por ciento
    Y el valor final es 17250 pesos

  Escenario: Usuario premium sin bonificación base no recibe extra
    Dado un monto de 5000 pesos
    Y el usuario es premium
    Cuando se procesa la recarga
    Entonces la bonificacion aplicada es 0 por ciento
    Y el valor final es 5000 pesos

  Esquema del escenario: Bonificación según el tramo del monto
    Dado un monto de <monto> pesos
    Cuando se procesa la recarga
    Entonces la bonificacion aplicada es <bono> por ciento
    Y el valor final es <valor_final> pesos

    Ejemplos:
      | monto | bono | valor_final |
      | 1000  | 0    | 1000        |
      | 9999  | 0    | 9999        |
      | 10000 | 10   | 11000       |
      | 29999 | 10   | 32998       |
      | 30000 | 25   | 37500       |
      | 50000 | 25   | 62500       |
