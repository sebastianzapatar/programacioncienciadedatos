# --------------------------------------------------------------------
# Clase 4 · Conjuntos
# Diapositiva: clases/clase-04-arreglos.html#conjuntos
#
# QUÉ VAS A APRENDER
#   Comparar grupos de datos y evitar elementos repetidos.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-04/conjuntos.py
# --------------------------------------------------------------------

# Un conjunto no guarda elementos repetidos y no usa posiciones.
a = {"edad", "ingresos", "ciudad", "ocupación"}
b = {"edad", "ingresos", "pasivos", "activos"}

# sorted() devuelve una lista ordenada para mostrar siempre el mismo orden.

# | une los dos conjuntos.
print("Unión:")
print(sorted(a | b))

# & toma lo que está en los dos.
print("Intersección:", sorted(a & b))

# - toma lo que está en a, pero no en b.
print("Solo en a:   ", sorted(a - b))

# ^ toma lo que está en uno de los dos, pero no en ambos.
print("En uno solo:")
print(sorted(a ^ b))

a.add("edad")       # no se repite
a.discard("género") # no falla si no existe
print(len(a))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Unión:
#   ['activos', 'ciudad', 'edad', 'ingresos', 'ocupación', 'pasivos']
#   Intersección: ['edad', 'ingresos']
#   Solo en a:    ['ciudad', 'ocupación']
#   En uno solo:
#   ['activos', 'ciudad', 'ocupación', 'pasivos']
#   4
#
# RETO
#   Crea dos conjuntos con materias tuyas y de otra persona. ¿Cuáles
#   tienen en común?
# --------------------------------------------------------------------
