# --------------------------------------------------------------------
# Clase 8 · Seaborn: satisfacción por clase
# Diapositiva: clases/clase-08-visualizacion.html#seaborn
#
# QUÉ VAS A APRENDER
#   Comparar grupos con una gráfica de barras.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-08/satisfaccion.py
#
# DATOS
#   Necesita datos/airline_loyalty.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "airline_loyalty.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "airline_loyalty.csv"

data = pd.read_csv(ruta, index_col=0)

fig, ax = plt.subplots(figsize=(7, 4.4))

# countplot cuenta las filas y dibuja las barras.
# x: un grupo de barras por cada clase
# hue: un color por cada nivel de satisfacción
# order: el orden en que aparecen las clases
# ax: el espacio donde se dibuja
sns.countplot(
    data=data, x="Class", hue="satisfaction",
    order=["Business", "Eco Plus", "Eco"],
    ax=ax,
)

ax.set_title("Satisfacción según la clase")
ax.set_xlabel("Clase")
ax.set_ylabel("Pasajeros")
plt.show()


# --------------------------------------------------------------------
# QUÉ DEBE APARECER
#   Aparecen dos barras por clase, como en la diapositiva,
#   pero con fondo claro y la leyenda en inglés.
#
# RETO
#   Cambia x="Class" por x="Type of Travel" y borra la línea de order.
# --------------------------------------------------------------------
