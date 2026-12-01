# --------------------------------------------------------------------
# Clase 2 · Factorial
# Diapositiva: clases/clase-02-algoritmos.html#factorial
#
# QUÉ VAS A APRENDER
#   Multiplicar una secuencia de números con un ciclo for.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/factorial.py
#
# PSEUDOCÓDIGO
#   ALGORITMO Factorial
#   INICIO
#     LEER n
#     fact ← 1
#     PARA i ← 1 HASTA n HACER
#       fact ← fact × i
#     FINPARA
#     ESCRIBIR n, «! =», fact
#   FIN
# --------------------------------------------------------------------

n = int(input("n: "))

# Empieza en 1 porque vamos a multiplicar.
# Si empezara en 0, el resultado siempre sería 0.
fact = 1

# range(1, n + 1) genera 1, 2, 3, ..., n. El valor final no se incluye.
for i in range(1, n + 1):
    fact = fact * i

print(f"{n}! = {fact}")


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   5
#
# SALIDA ESPERADA (Python 3.15.2)
#   n: 5
#   5! = 120
#
# RETO
#   Prueba con 0. ¿Por qué el resultado es 1?
# --------------------------------------------------------------------
