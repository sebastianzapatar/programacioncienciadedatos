# --------------------------------------------------------------------
# Clase 1 · Tu primer programa
# Diapositiva: clases/clase-01-entorno.html#ejecutar
#
# QUÉ VAS A APRENDER
#   Pedir un dato, guardarlo en una variable y mostrar un mensaje.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/main.py
# --------------------------------------------------------------------

# sys es un módulo de Python. Aquí nos dice qué versión estamos usando.
import sys

# input() muestra la pregunta y espera a que escribas y pulses Enter.
nombre = input("¿Cómo te llamas? ")

print(f"¡Hola, {nombre}!")

# sys.version es un texto largo. split() lo divide por los espacios
# y [0] toma la primera parte: el número de la versión.
print(f"Usas Python {sys.version.split()[0]}")


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   Ana
#
# SALIDA ESPERADA (Python 3.15.2)
#   ¿Cómo te llamas? Ana
#   ¡Hola, Ana!
#   Usas Python 3.15.2
#
# RETO
#   Pregunta también la ciudad e inclúyela en el saludo.
# --------------------------------------------------------------------
