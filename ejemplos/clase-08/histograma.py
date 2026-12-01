# --------------------------------------------------------------------
# Clase 8 · Matplotlib: distribución de la edad
# Diapositiva: clases/clase-08-visualizacion.html#matplotlib
#
# QUÉ VAS A APRENDER
#   Crear un histograma, con título y nombres en los ejes.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-08/histograma.py
#
# DATOS
#   Necesita datos/airline_loyalty.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "airline_loyalty.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "airline_loyalty.csv"

data = pd.read_csv(ruta, index_col=0)

# fig es toda la figura y ax es el espacio donde se dibuja la gráfica.
# figsize define el ancho y el alto en pulgadas.
fig, ax = plt.subplots(figsize=(7, 4.4))

# bins define los intervalos: de 5 en 5 años.
ax.hist(data["Age"], bins=range(5, 91, 5),
        color="#0284c7", edgecolor="white")

ax.set_title("Edad de los pasajeros")
ax.set_xlabel("Edad (años)")
ax.set_ylabel("Pasajeros")

# Muestra la gráfica. Si se abre en una ventana aparte,
# el programa termina cuando la cierras.
plt.show()


# --------------------------------------------------------------------
# QUÉ DEBE APARECER
#   Aparece un histograma como el de la diapositiva, pero con fondo claro.
#
# RETO
#   Cambia el último 5 de range() por 10. ¿Qué cambia en la gráfica?
# --------------------------------------------------------------------
