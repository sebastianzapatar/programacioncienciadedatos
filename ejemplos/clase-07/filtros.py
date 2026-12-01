# --------------------------------------------------------------------
# Clase 7 · pandas: seleccionar y filtrar
# Diapositiva: clases/clase-07-numpy-pandas.html#seleccion
#
# QUÉ VAS A APRENDER
#   Elegir filas y columnas con loc, iloc y condiciones.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/filtros.py
# --------------------------------------------------------------------

import pandas as pd

# Cada llave es una columna y cada lista tiene los datos de esa columna.
estudiantes = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Sara", "Pedro", "Laura"],
    "programa": ["Sistemas", "Datos", "Datos", "Sistemas", "Datos"],
    "nota": [4.2, 3.5, 4.7, 2.9, 4.0],
    "asistencia": [0.95, 0.80, 0.98, 0.70, 0.88],
})

# loc: etiquetas, incluye el final
# Toma las filas 0 y 1, y las columnas nombre y nota.
print(estudiantes.loc[0:1, ["nombre", "nota"]])

# iloc: posiciones, no incluye el final
# Toma solo la fila 0, y las columnas 0 y 1.
print(estudiantes.iloc[0:1, 0:2])

# & significa "y". Cada condición va entre paréntesis.
filtro = ((estudiantes["nota"] >= 4)
          & (estudiantes["asistencia"] >= 0.9))

# Deja solo las filas en las que el filtro es True.
print(estudiantes[filtro])


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#     nombre  nota
#   0    Ana   4.2
#   1   Luis   3.5
#     nombre  programa
#   0    Ana  Sistemas
#     nombre  programa  nota  asistencia
#   0    Ana  Sistemas   4.2        0.95
#   2   Sara     Datos   4.7        0.98
#
# RETO
#   Muestra quiénes son de Datos o tienen una nota menor que 3. Usa |.
# --------------------------------------------------------------------
