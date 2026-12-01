# --------------------------------------------------------------------
# Clase 4 · Diccionarios
# Diapositiva: clases/clase-04-arreglos.html#diccionarios
#
# QUÉ VAS A APRENDER
#   Guardar datos con llaves, consultarlos, cambiarlos y recorrerlos.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-04/diccionarios.py
# --------------------------------------------------------------------

# Cada dato tiene una llave (como "nombre") y un valor (como "Ana").
estudiante = {"nombre": "Ana", "edad": 21, "promedio": 4.3}

# Con corchetes, la llave debe existir. Si no, Python muestra un error.
print(estudiante["nombre"])

# get() permite indicar qué devolver si la llave no existe.
print(estudiante.get("ciudad", "sin dato"))

# Si la llave existe, su valor cambia. Si no existe, se agrega.
estudiante["promedio"] = 4.5
estudiante.update({"ciudad": "Medellín"})

# pop() quita la llave y devuelve su valor.
edad = estudiante.pop("edad")
print("Eliminado:", edad)

# items() entrega cada llave con su valor.
for llave, valor in estudiante.items():
    print(llave, "→", valor)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Ana
#   sin dato
#   Eliminado: 21
#   nombre → Ana
#   promedio → 4.5
#   ciudad → Medellín
#
# RETO
#   Agrega el programa académico y cambia el promedio.
# --------------------------------------------------------------------
