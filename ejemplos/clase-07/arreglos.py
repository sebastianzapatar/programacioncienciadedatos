# --------------------------------------------------------------------
# Clase 7 · NumPy: crear arreglos
# Diapositiva: clases/clase-07-numpy-pandas.html#numpy
#
# QUÉ VAS A APRENDER
#   Crear arreglos de NumPy y conocer su forma, sus dimensiones y su
#   tamaño.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/arreglos.py
# --------------------------------------------------------------------

# np es el nombre corto que se usa normalmente para NumPy.
import numpy as np

# Cada lista interna es una fila de la matriz.
matriz = np.array([[10, 20, 30], [40, 50, 60]])

# shape: filas y columnas | ndim: dimensiones | size: total de elementos
print(matriz.shape, matriz.ndim, matriz.size)

# arange(inicio, fin, paso) no incluye el final.
print(np.arange(0, 20, 5))

# linspace(inicio, fin, cantidad) sí incluye el final
# y deja la misma distancia entre los valores.
print(np.linspace(0, 1, 5))

# reshape(2, 3) organiza los 6 valores en 2 filas y 3 columnas.
print(np.arange(1, 7).reshape(2, 3))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   (2, 3) 2 6
#   [ 0  5 10 15]
#   [0.   0.25 0.5  0.75 1.  ]
#   [[1 2 3]
#    [4 5 6]]
#
# RETO
#   Crea un arreglo con los números del 1 al 12 y organízalo en 3
#   filas y 4 columnas.
# --------------------------------------------------------------------
