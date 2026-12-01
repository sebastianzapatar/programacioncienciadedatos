# --------------------------------------------------------------------
# Clase 7 · NumPy: operar con todos los datos
# Diapositiva: clases/clase-07-numpy-pandas.html#vectorizar
#
# QUÉ VAS A APRENDER
#   Hacer cálculos y filtrar datos sin escribir ciclos.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/vectorizar.py
# --------------------------------------------------------------------

import numpy as np

ventas = np.array([100, 200, 150, 300])

# La operación se aplica a todos los valores, sin escribir un ciclo.
print(ventas + 10)

# Multiplicar por 1.19 agrega un IVA del 19 %.
print((ventas * 1.19).round(2))

# ventas > 150 da True o False para cada venta.
# Entre corchetes, deja solo las que dan True.
print(ventas[ventas > 150])   # filtro

notas = np.array([3.5, 4.6, 2.0, 2.5, 5.0, 4.7])

# La mediana es el valor central al ordenar los datos. Como hay
# una cantidad par, es el promedio de los dos valores centrales.
# La desviación mide qué tan lejos suelen estar los datos de la media.
print("Media:     ", notas.mean().round(2))
print("Mediana:   ", np.median(notas).round(2))
print("Desviación:", notas.std().round(2))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   [110 210 160 310]
#   [119.  238.  178.5 357. ]
#   [200 300]
#   Media:      3.72
#   Mediana:    4.05
#   Desviación: 1.15
#
# RETO
#   Aplica un descuento del 10 % a las ventas mayores que 150.
# --------------------------------------------------------------------
