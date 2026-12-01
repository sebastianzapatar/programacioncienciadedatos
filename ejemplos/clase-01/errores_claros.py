# --------------------------------------------------------------------
# Clase 1 · Errores más claros en Python 3.15
# Diapositiva: clases/clase-01-entorno.html#novedades
#
# QUÉ VAS A APRENDER
#   Leer un mensaje de error y usar la sugerencia de Python para
#   corregirlo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/errores_claros.py
# --------------------------------------------------------------------

notas = [4.2, 3.5]

# Las listas de Python no tienen un método push().
# Esta línea falla a propósito: lee el final del mensaje.
notas.push(4.7)


# --------------------------------------------------------------------
# Este ejemplo termina con un error A PROPÓSITO.
# Abajo verás solo la última línea del mensaje.
#
# SALIDA ESPERADA (Python 3.15.2)
#   AttributeError: 'list' object has no attribute 'push'. Did you mean '.append'?
#
# RETO
#   Cambia push por el método que sugiere Python y muestra la lista.
# --------------------------------------------------------------------
