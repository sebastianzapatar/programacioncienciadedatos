# --------------------------------------------------------------------
# Clase 1 · Unir listas con *
# Diapositiva: clases/clase-01-entorno.html#novedades-2
#
# QUÉ VAS A APRENDER
#   Convertir una lista de listas en una sola lista.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/unir_listas.py
# --------------------------------------------------------------------

# Cada lista interna guarda las notas de un grupo.
grupos = [[4.2, 3.5], [4.7], [2.9]]

# for g in grupos recorre los grupos y *g saca las notas de cada uno.
# Usar * de esta forma es nuevo en Python 3.15.
print([*g for g in grupos])


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   [4.2, 3.5, 4.7, 2.9]
#
# RETO
#   Agrega otro grupo con tres notas y ejecuta el programa de nuevo.
# --------------------------------------------------------------------
