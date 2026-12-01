# --------------------------------------------------------------------
# Clase 1 · Carga diferida con lazy import
# Diapositiva: clases/clase-01-entorno.html#novedades-2
#
# QUÉ VAS A APRENDER
#   Cargar un módulo solo cuando el programa lo necesita.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/carga_diferida.py
# --------------------------------------------------------------------

# lazy es nuevo en Python 3.15: todavía no carga el módulo json.
lazy import json   # aún no se carga

# El módulo se carga aquí, la primera vez que lo usamos.
# json.loads() convierte un texto en formato JSON en un diccionario.
print(json.loads('{"nota": 4.5}'))  # se carga aquí


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   {'nota': 4.5}
#
# RETO
#   Agrega "nombre": "Ana" al texto JSON y muestra solo el nombre.
# --------------------------------------------------------------------
