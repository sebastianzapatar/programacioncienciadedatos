# --------------------------------------------------------------------
# Clase 1 · frozendict: un diccionario que no cambia
# Diapositiva: clases/clase-01-entorno.html#novedades
#
# QUÉ VAS A APRENDER
#   Guardar datos que el programa no debe modificar.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/diccionario_fijo.py
# --------------------------------------------------------------------

# frozendict es nuevo en Python 3.15. Funciona como un diccionario,
# pero no se puede modificar después de crearlo.
config = frozendict(iva=19, moneda="COP")

# Para leer un dato, usamos su llave entre corchetes.
print(config["iva"])

# Esta línea falla a propósito: intenta cambiar un valor.
config["iva"] = 0


# --------------------------------------------------------------------
# Este ejemplo termina con un error A PROPÓSITO.
# Abajo verás solo la última línea del mensaje.
#
# SALIDA ESPERADA (Python 3.15.2)
#   19
#   TypeError: 'frozendict' object does not support item assignment
#
# RETO
#   Borra la última línea y muestra también la moneda.
# --------------------------------------------------------------------
