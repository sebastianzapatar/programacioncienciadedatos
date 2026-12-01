# --------------------------------------------------------------------
# Clase 7 · pandas: datos nulos
# Diapositiva: clases/clase-07-numpy-pandas.html#nulos
#
# QUÉ VAS A APRENDER
#   Encontrar datos que faltan y comparar dos formas de tratarlos.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-07/nulos.py
# --------------------------------------------------------------------

import numpy as np
import pandas as pd

# np.nan indica que falta un dato.
df = pd.DataFrame({
    "nombre": ["Ana", "Luis", "Pablo"],
    "nota": [4.0, 3.0, np.nan],
})

# isna() marca los datos que faltan y sum() los cuenta por columna.
print(df.isna().sum())

# Opción 1: quitar las filas que no tienen nota.
print(df.dropna(subset=["nota"]))

# Opción 2: reemplazar la nota que falta con la mediana.
print(df.fillna({"nota": df["nota"].median()}))

# Ninguna de las dos opciones cambia df: ambas devuelven una tabla nueva.


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   nombre    0
#   nota      1
#   dtype: int64
#     nombre  nota
#   0    Ana   4.0
#   1   Luis   3.0
#     nombre  nota
#   0    Ana   4.0
#   1   Luis   3.0
#   2  Pablo   3.5
#
# RETO
#   Reemplaza el dato con la media en lugar de la mediana y compara.
# --------------------------------------------------------------------
