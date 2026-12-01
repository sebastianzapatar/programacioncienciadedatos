# --------------------------------------------------------------------
# Clase 5 · Usar funciones de un módulo
# Diapositiva: clases/clase-05-funciones.html#modulos
#
# QUÉ VAS A APRENDER
#   Importar un módulo y usar el resultado de una función como entrada
#   de otra.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/dados.py
# --------------------------------------------------------------------

# random es un módulo incluido en Python. Genera números al azar.
import random


def lanzar_dados():
    # randint(1, 6) incluye el 1 y el 6.
    # Al separar dos valores con una coma, devolvemos una tupla.
    return random.randint(1, 6), random.randint(1, 6)


def evaluar_jugada(dado_1, dado_2):
    suma = dado_1 + dado_2
    if suma < 4:
        return f"{suma}: ¡Lamentable!"
    elif suma < 9:
        return f"{suma}: Parece prometedora"

    # Si llega aquí, la suma es 9 o mayor.
    return f"{suma}: ¡Excelente jugada!"


random.seed(7)  # para repetir los mismos resultados

# Usamos _ cuando no necesitamos el valor de cada vuelta.
for _ in range(3):
    # El * separa la tupla: cada dado llega como un argumento.
    print(evaluar_jugada(*lanzar_dados()))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   5: Parece prometedora
#   10: ¡Excelente jugada!
#   2: ¡Lamentable!
#
# RETO
#   Borra la línea de random.seed(7) y ejecuta el programa varias
#   veces. ¿Qué cambia?
# --------------------------------------------------------------------
