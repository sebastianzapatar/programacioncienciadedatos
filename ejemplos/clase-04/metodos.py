# --------------------------------------------------------------------
# Clase 4 · Listas: modificar los datos
# Diapositiva: clases/clase-04-arreglos.html#metodos-listas
#
# QUÉ VAS A APRENDER
#   Agregar, quitar, contar, buscar y ordenar elementos de una lista.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-04/metodos.py
# --------------------------------------------------------------------

datos = [2, 3, 5, 1]

# Agregar elementos
datos.append(2)       # agrega al final
datos.insert(1, 9)    # agrega en la posición 1
datos.extend([7, 8])  # agrega varios
print(datos, "| cantidad de 2:", datos.count(2))

# Quitar elementos
datos.remove(2)       # quita el primer 2
ultimo = datos.pop()  # quita y devuelve el último
print(datos, "| eliminado:", ultimo)

# sort() cambia la lista original. reverse=True ordena de mayor a menor.
datos.sort(reverse=True)

# index() dice en qué posición está un valor.
print(datos, "| posición del 9:", datos.index(9))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   [2, 9, 3, 5, 1, 2, 7, 8] | cantidad de 2: 2
#   [9, 3, 5, 1, 2, 7] | eliminado: 8
#   [9, 7, 5, 3, 2, 1] | posición del 9: 0
#
# RETO
#   Ordena la lista de menor a mayor y elimina el primer elemento con
#   pop(0).
# --------------------------------------------------------------------
