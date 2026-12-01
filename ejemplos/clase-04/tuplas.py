# --------------------------------------------------------------------
# Clase 4 · Tuplas
# Diapositiva: clases/clase-04-arreglos.html#tuplas
#
# QUÉ VAS A APRENDER
#   Crear una tupla, separar sus valores y comprobar que no se puede
#   modificar.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-04/tuplas.py
# --------------------------------------------------------------------

# Una tupla se parece a una lista, pero no se puede modificar.
coordenada = (6.2442, -75.5812)

# Guardamos cada valor de la tupla en una variable.
latitud, longitud = coordenada
print(latitud, longitud)

# Los paréntesis solos no crean una tupla de un elemento: falta la coma.
print(type((10,)))  # la coma crea la tupla
print(type((10)))

# Esta línea falla a propósito: intenta cambiar un valor.
coordenada[0] = 5.0


# --------------------------------------------------------------------
# Este ejemplo termina con un error A PROPÓSITO.
# Abajo verás solo la última línea del mensaje.
#
# SALIDA ESPERADA (Python 3.15.2)
#   6.2442 -75.5812
#   <class 'tuple'>
#   <class 'int'>
#   TypeError: 'tuple' object does not support item assignment
#
# RETO
#   Borra la última línea. Después crea una tupla con tres notas y
#   calcula su promedio.
# --------------------------------------------------------------------
