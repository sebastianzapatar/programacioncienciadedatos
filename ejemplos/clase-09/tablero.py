# --------------------------------------------------------------------
# Clase 9 · Tablero con Streamlit
# Diapositiva: clases/clase-09-proyectos.html#tablero
#
# QUÉ VAS A APRENDER
#   Crear un tablero web que cambia según lo que elija la persona.
#
# CÓMO EJECUTARLO
#   Con clic derecho → Run no se abre el tablero: usa la terminal.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run streamlit run clase-09/tablero.py
#
# DATOS
#   Necesita datos/airline_loyalty.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

from pathlib import Path
import pandas as pd
import streamlit as st

# Streamlit vuelve a ejecutar este archivo cada vez que cambias un filtro.
st.set_page_config(page_title="Aerolínea", layout="wide")
st.title("Satisfacción de pasajeros")

# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "airline_loyalty.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "airline_loyalty.csv"

data = pd.read_csv(ruta, index_col=0)

# unique() obtiene las clases sin repetir y sorted() las ordena.
# selectbox muestra la lista y devuelve la clase elegida.
clase = st.selectbox("Clase", sorted(data["Class"].unique()))

# Dejamos solo los pasajeros de esa clase.
filtro = data[data["Class"] == clase]

# Mostramos el total y una gráfica de barras.
st.metric("Pasajeros", len(filtro))
st.bar_chart(filtro["satisfaction"].value_counts())


# --------------------------------------------------------------------
# QUÉ DEBE APARECER
#   El tablero se abre en el navegador, con una lista para elegir la clase,
#   la cantidad de pasajeros y una gráfica de barras.
#
# RETO
#   Agrega un filtro por tipo de viaje ("Type of Travel").
# --------------------------------------------------------------------
