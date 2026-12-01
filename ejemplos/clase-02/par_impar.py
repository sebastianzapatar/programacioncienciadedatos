# --------------------------------------------------------------------
# Clase 2 · Par o impar
# Diapositiva: clases/clase-02-algoritmos.html#par
#
# QUÉ VAS A APRENDER
#   Tomar una decisión con if y else usando el residuo de una
#   división.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/par_impar.py
#
# PSEUDOCÓDIGO
#   ALGORITMO ParOImpar
#   INICIO
#     LEER n
#     SI n MOD 2 = 0 ENTONCES
#       ESCRIBIR «n es par»
#     SINO
#       ESCRIBIR «n es impar»
#     FINSI
#   FIN
# --------------------------------------------------------------------

# int() convierte el texto en un número entero.
n = int(input("Número: "))

# % calcula el residuo de la división (MOD en el pseudocódigo).
# Si al dividir entre 2 sobra 0, el número es par.
if n % 2 == 0:
    print(n, "es par")
else:
    print(n, "es impar")


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   7
#
# SALIDA ESPERADA (Python 3.15.2)
#   Número: 7
#   7 es impar
#
# RETO
#   Cambia el programa para que diga si el número es múltiplo de 3.
# --------------------------------------------------------------------
