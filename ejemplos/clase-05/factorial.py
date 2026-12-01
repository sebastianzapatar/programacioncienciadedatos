# --------------------------------------------------------------------
# Clase 5 · Función factorial
# Diapositiva: clases/clase-05-funciones.html#actividad
#
# QUÉ VAS A APRENDER
#   Convertir un algoritmo que ya conoces en una función. Es parte de
#   la actividad.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/factorial.py
# --------------------------------------------------------------------

def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        # Es lo mismo que: resultado = resultado * i
        resultado *= i
    return resultado


# Con 0, el ciclo no se repite y la función devuelve 1.
print(factorial(5), factorial(0))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   120 1
#
# RETO
#   Haz que avise si recibe un número negativo.
# --------------------------------------------------------------------
