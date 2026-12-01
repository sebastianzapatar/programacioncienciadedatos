# --------------------------------------------------------------------
# Clase 3 · Decisiones con if, elif y else
# Diapositiva: clases/clase-03-fundamentos.html#condicionales
#
# QUÉ VAS A APRENDER
#   Elegir entre varias opciones combinando condiciones con and.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/mayor.py
# --------------------------------------------------------------------

a, b, c = 12, 30, 25

# Python revisa las condiciones de arriba abajo
# y solo ejecuta el primer bloque que se cumple.
if a >= b and a >= c:      # and: las dos condiciones deben cumplirse
    mayor = a
elif b >= a and b >= c:    # solo se revisa si la anterior no se cumplió
    mayor = b
else:                      # si ninguna se cumplió, el mayor es c
    mayor = c

print(f"El mayor es {mayor}")


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   El mayor es 30
#
# RETO
#   Prueba con 30, 30 y 25. Luego cambia >= por >. ¿Qué pasa con el
#   empate?
# --------------------------------------------------------------------
