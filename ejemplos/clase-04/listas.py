# --------------------------------------------------------------------
# Clase 4 · Listas: acceder a los datos
# Diapositiva: clases/clase-04-arreglos.html#listas
#
# QUÉ VAS A APRENDER
#   Obtener uno o varios elementos de una lista.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-04/listas.py
# --------------------------------------------------------------------

# Posiciones:     0     1     2     3     4
temperatura = [23.5, 24.1, 22.8, 12.0, 20.0]

# Las posiciones empiezan en 0: la posición 2 es el tercer elemento.
print(temperatura[2])     # tercera posición

# Los números negativos cuentan desde el final.
print(temperatura[-1])    # última

# [inicio:fin] no incluye la posición final.
print(temperatura[1:4])   # posiciones 1, 2 y 3

# [inicio:fin:paso]. Si no escribes inicio ni fin, recorre toda la lista.
print(temperatura[::2])   # una de cada dos
print(temperatura[::-1])  # en orden inverso


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   22.8
#   20.0
#   [24.1, 22.8, 12.0]
#   [23.5, 22.8, 20.0]
#   [20.0, 12.0, 22.8, 24.1, 23.5]
#
# RETO
#   Muestra las dos últimas temperaturas en una sola línea de código.
# --------------------------------------------------------------------
