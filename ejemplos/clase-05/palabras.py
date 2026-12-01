# --------------------------------------------------------------------
# Clase 5 · Invertir una palabra
# Diapositiva: clases/clase-05-funciones.html#actividad
#
# QUÉ VAS A APRENDER
#   Usar índices para invertir un texto. Es parte de la actividad.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/palabras.py
# --------------------------------------------------------------------

def invertir_palabra(palabra):
    # El paso -1 recorre el texto desde el final hasta el comienzo.
    return palabra[::-1]


print(invertir_palabra("Hola"))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   aloH
#
# RETO
#   Crea es_palindromo(palabra) usando invertir_palabra().
# --------------------------------------------------------------------
