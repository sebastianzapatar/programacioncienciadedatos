# --------------------------------------------------------------------
# Clase 7 · pandas: crear una tabla
# Diapositiva: clases/clase-07-numpy-pandas.html#dataframe
#
# QUÉ VAS A APRENDER
#   Crear un DataFrame a partir de un diccionario.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/estudiantes.py
# --------------------------------------------------------------------

import pandas as pd

# Cada llave es una columna y cada lista tiene los datos de esa columna.
estudiantes = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Sara", "Pedro", "Laura"],
    "programa": ["Sistemas", "Datos", "Datos", "Sistemas", "Datos"],
    "nota": [4.2, 3.5, 4.7, 2.9, 4.0],
    "asistencia": [0.95, 0.80, 0.98, 0.70, 0.88],
})

# La primera columna que aparece, sin nombre, es el índice.
print(estudiantes)

# shape muestra la cantidad de filas y columnas.
print(estudiantes.shape)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#     nombre  programa  nota  asistencia
#   0    Ana  Sistemas   4.2        0.95
#   1   Luis     Datos   3.5        0.80
#   2   Sara     Datos   4.7        0.98
#   3  Pedro  Sistemas   2.9        0.70
#   4  Laura     Datos   4.0        0.88
#   (5, 4)
#
# RETO
#   Agrega una columna con la edad de cada estudiante.
# --------------------------------------------------------------------
