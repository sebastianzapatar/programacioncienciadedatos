# --------------------------------------------------------------------
# Clase 5 · Funciones que reciben listas
# Diapositiva: clases/clase-05-funciones.html#listas
#
# QUÉ VAS A APRENDER
#   Recorrer una lista dentro de una función y decidir cuándo devolver
#   el resultado.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/listas.py
# --------------------------------------------------------------------

def validar_positivos(lista):
    for numero in lista:
        if numero <= 0:
            # return termina la función: ya no hace falta revisar más.
            return False

    # Está fuera del ciclo. Llega aquí solo si todos son positivos.
    return True


# Suma solo los números menores que el umbral.
def sumar_menor(lista, umbral):
    suma = 0
    for numero in lista:
        if numero < umbral:
            suma = suma + numero
    return suma


print(validar_positivos([2, 4, 6]))
print(validar_positivos([1, 2, -1]))
print(sumar_menor([1, 12, 3, 19, 100, 20], 30))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   True
#   False
#   55
#
# RETO
#   Crea una función que cuente cuántos números de una lista son
#   pares.
# --------------------------------------------------------------------
