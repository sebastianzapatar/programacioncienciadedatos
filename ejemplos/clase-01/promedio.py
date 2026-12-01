# --------------------------------------------------------------------
# Clase 1 · Encuentra el error con el depurador
# Diapositiva: clases/clase-01-entorno.html#depurador
#
# QUÉ VAS A APRENDER
#   Usar el depurador para encontrar un error de lógica: el programa
#   termina, pero el resultado está mal.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/promedio.py
# --------------------------------------------------------------------

# Este programa tiene un error a propósito.
# El promedio de estas notas debería ser 4.0.
notas = [3.0, 4.0, 5.0]
suma = 0

for nota in notas:
    # Pon aquí el punto rojo, elige Debug y avanza con F8 (Step Over).
    # Mira cuánto vale suma en cada vuelta.
    suma = nota

print("Promedio:", suma / len(notas))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Promedio: 1.6666666666666667
#
# RETO
#   Corrige el programa para que muestre 4.0. La solución está en la
#   diapositiva.
# --------------------------------------------------------------------
