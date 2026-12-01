# --------------------------------------------------------------------
# Clase 7 · pandas: leer y explorar un archivo
# Diapositiva: clases/clase-07-numpy-pandas.html#leer
#
# QUÉ VAS A APRENDER
#   Leer un archivo CSV y revisar su tamaño, sus datos nulos y sus
#   valores.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/aerolinea.py
#
# DATOS
#   Necesita datos/airline_loyalty.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

from pathlib import Path
import pandas as pd

# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "airline_loyalty.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "airline_loyalty.csv"

# index_col=0 usa la primera columna del archivo como índice.
data = pd.read_csv(ruta, index_col=0)

# Cantidad de filas y columnas
print(data.shape)

# Promedio, mínimo y máximo de dos columnas
columnas = ["Age", "Flight Distance"]
print(data[columnas].agg(["mean", "min", "max"]).round(1))

# Contamos los nulos y mostramos solo las columnas que tienen alguno.
nulos = data.isna().sum()
print(nulos[nulos > 0])

# value_counts() cuenta cuántas veces aparece cada respuesta.
print(data["satisfaction"].value_counts())


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   (103904, 24)
#          Age  Flight Distance
#   mean  39.4           1189.4
#   min    7.0             31.0
#   max   85.0           4983.0
#   Arrival Delay in Minutes    310
#   dtype: int64
#   satisfaction
#   neutral or dissatisfied    58879
#   satisfied                  45025
#   Name: count, dtype: int64
#
# RETO
#   Empieza la actividad: calcula la edad promedio por clase con
#   groupby("Class").
# --------------------------------------------------------------------
