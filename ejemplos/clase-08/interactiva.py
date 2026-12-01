# --------------------------------------------------------------------
# Clase 8 · Plotly: gráfica interactiva
# Diapositiva: clases/clase-08-visualizacion.html#plotly
#
# QUÉ VAS A APRENDER
#   Crear una gráfica interactiva y guardarla como página web.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-08/interactiva.py
#
# DATOS
#   Necesita datos/airline_loyalty.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

from pathlib import Path
import pandas as pd
import plotly.express as px

# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "airline_loyalty.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "airline_loyalty.csv"

data = pd.read_csv(ruta, index_col=0)

fig = px.histogram(
    data,
    x="Flight Distance",   # columna del eje horizontal
    color="satisfaction",  # un color por cada respuesta
    nbins=15,              # cantidad máxima de intervalos
    title="Distancia de vuelo y satisfacción",
)

# Abre la gráfica en el navegador.
fig.show()

# La guarda como página web en la carpeta donde se ejecuta el programa.
# El archivo incluye los datos de la gráfica: revísalos antes de compartirlo.
fig.write_html("resultados_interactivos.html")


# --------------------------------------------------------------------
# QUÉ DEBE APARECER
#   La gráfica se abre en el navegador y se crea el archivo
#   resultados_interactivos.html.
#
# RETO
#   Cambia nbins por 40 y color por "Class".
# --------------------------------------------------------------------
