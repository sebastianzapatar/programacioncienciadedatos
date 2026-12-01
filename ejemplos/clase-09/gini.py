# --------------------------------------------------------------------
# Clase 9 · ¿Cómo decide un árbol?
# Diapositiva: clases/clase-09-proyectos.html#gini
#
# QUÉ VAS A APRENDER
#   Calcular el índice Gini para medir qué tan mezclado está un grupo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-09/gini.py
# --------------------------------------------------------------------

import numpy as np


def criterio_gini(y):
    # unique() encuentra las clases y cuenta cuántas veces aparece cada una.
    # Usamos _ para el primer resultado porque solo necesitamos los conteos.
    _, conteos = np.unique(y, return_counts=True)

    # Qué parte del grupo pertenece a cada clase
    proporciones = conteos / len(y)

    # Gini = 1 - suma de las proporciones al cuadrado
    return 1 - np.sum(proporciones ** 2)


# El primer grupo tiene una sola clase y el último está repartido por igual.
for grupo in ([0, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 1]):
    print(grupo, "→", float(criterio_gini(grupo)))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   [0, 0, 0, 0] → 0.0
#   [0, 0, 0, 1] → 0.375
#   [0, 0, 1, 1] → 0.5
#
# RETO
#   Prueba con un grupo de tres clases, como [0, 1, 2]. ¿Qué valor
#   obtienes?
# --------------------------------------------------------------------
