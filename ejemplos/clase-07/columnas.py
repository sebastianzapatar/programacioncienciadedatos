# --------------------------------------------------------------------
# Clase 7 · pandas: crear columnas y ordenar
# Diapositiva: clases/clase-07-numpy-pandas.html#transformar
#
# QUÉ VAS A APRENDER
#   Crear columnas a partir de otras y ordenar una tabla.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/columnas.py
# --------------------------------------------------------------------

import pandas as pd

# Cada llave es una columna y cada lista tiene los datos de esa columna.
estudiantes = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Sara", "Pedro", "Laura"],
    "programa": ["Sistemas", "Datos", "Datos", "Sistemas", "Datos"],
    "nota": [4.2, 3.5, 4.7, 2.9, 4.0],
    "asistencia": [0.95, 0.80, 0.98, 0.70, 0.88],
})


# Recibe una nota y devuelve su nivel.
def clasificar_nota(nota):
    if nota >= 4.0:
        return "Alto"
    elif nota >= 3.0:
        return "Medio"
    return "Bajo"


# Esta columna guarda True o False en cada fila.
estudiantes["aprobado"] = estudiantes["nota"] >= 3

# apply() usa la función con cada nota.
# Va sin paréntesis porque pandas se encarga de llamarla.
estudiantes["nivel"] = estudiantes["nota"].apply(clasificar_nota)

columnas = ["nombre", "nota", "aprobado", "nivel"]

# ascending=False ordena de mayor a menor.
# [columnas] elige las columnas que queremos mostrar.
print(estudiantes.sort_values("nota", ascending=False)[columnas])


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#     nombre  nota  aprobado  nivel
#   2   Sara   4.7      True   Alto
#   0    Ana   4.2      True   Alto
#   4  Laura   4.0      True   Alto
#   1   Luis   3.5      True  Medio
#   3  Pedro   2.9     False   Bajo
#
# RETO
#   Agrega el nivel "Excelente" para las notas desde 4.5.
# --------------------------------------------------------------------
