# --------------------------------------------------------------------
# Clase 7 · pandas: agrupar y resumir
# Diapositiva: clases/clase-07-numpy-pandas.html#agrupar
#
# QUÉ VAS A APRENDER
#   Agrupar filas y calcular varios resultados para cada grupo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/resumen.py
# --------------------------------------------------------------------

import pandas as pd

# Cada llave es una columna y cada lista tiene los datos de esa columna.
estudiantes = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Sara", "Pedro", "Laura"],
    "programa": ["Sistemas", "Datos", "Datos", "Sistemas", "Datos"],
    "nota": [4.2, 3.5, 4.7, 2.9, 4.0],
    "asistencia": [0.95, 0.80, 0.98, 0.70, 0.88],
})

# groupby("programa") forma un grupo por cada programa.
# En agg(), cada línea crea una columna:
# nombre_nuevo=("columna que se usa", "cálculo")
resumen = estudiantes.groupby("programa").agg(
    cantidad=("nombre", "count"),
    promedio=("nota", "mean"),
    maxima=("nota", "max"),
)

# Redondeamos los números a dos decimales.
print(resumen.round(2))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#             cantidad  promedio  maxima
#   programa
#   Datos            3      4.07     4.7
#   Sistemas         2      3.55     4.2
#
# RETO
#   Agrega la nota mínima y la asistencia promedio de cada programa.
# --------------------------------------------------------------------
