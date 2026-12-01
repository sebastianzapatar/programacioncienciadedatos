# --------------------------------------------------------------------
# Clase 3 · Operadores
# Diapositiva: clases/clase-03-fundamentos.html#operadores
#
# QUÉ VAS A APRENDER
#   Usar operadores aritméticos, relacionales y lógicos, y entender en
#   qué orden se evalúan.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/operadores.py
# --------------------------------------------------------------------

x, y, z = 32, 25, 14

# /  divide y da un decimal
# // da la parte entera de esta división
# %  da el residuo
print(17 / 5, 17 // 5, 17 % 5)

# Orden: primero la potencia (**), luego la división (/)
# y por último la suma y la resta.
print(x + y ** 2 - z / y)

# Las cuentas se hacen antes que la comparación (>=).
# El resultado es True o False.
print(x + y / z >= x ** y)

# Orden: primero las comparaciones, luego not y por último or.
# Con or, basta con que una de las partes sea verdadera.
print(not y > x or z <= y)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   3.4 3 2
#   656.44
#   False
#   True
#
# RETO
#   Agrega paréntesis a la segunda operación para sumar x + y antes de
#   elevar al cuadrado.
# --------------------------------------------------------------------
