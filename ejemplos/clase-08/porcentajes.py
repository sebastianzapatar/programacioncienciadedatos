# --------------------------------------------------------------------
# Clase 8 · Comparar cantidades y porcentajes
# Diapositiva: clases/clase-08-visualizacion.html#porcentajes
#
# QUÉ VAS A APRENDER
#   Calcular la tabla de la diapositiva y comparar grupos de distinto
#   tamaño.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-08/porcentajes.py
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

data = pd.read_csv(ruta, index_col=0)

# crosstab() cuenta los pasajeros de cada clase según su satisfacción.
cantidades = pd.crosstab(data["Class"], data["satisfaction"])
print(cantidades)

# Sumamos cada fila (axis=1) para saber cuántos pasajeros hay por clase.
total = cantidades.sum(axis=1)

# Porcentaje = satisfechos / total de la clase × 100
print((cantidades["satisfied"] / total * 100).round(1))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   satisfaction  neutral or dissatisfied  satisfied
#   Class
#   Business                        15185      34480
#   Eco                             38044       8701
#   Eco Plus                         5650       1844
#   Class
#   Business    69.4
#   Eco         18.6
#   Eco Plus    24.6
#   dtype: float64
#
# RETO
#   Haz la misma comparación con la columna "Type of Travel".
# --------------------------------------------------------------------
