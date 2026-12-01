# --------------------------------------------------------------------
# Clase 2 · Secuencia de Fibonacci
# Diapositiva: clases/clase-02-algoritmos.html#fibonacci
#
# QUÉ VAS A APRENDER
#   Actualizar dos variables al mismo tiempo para generar una
#   secuencia.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/fibonacci.py
#
# PSEUDOCÓDIGO
#   ALGORITMO Fibonacci
#   INICIO
#     LEER n
#     a ← 0
#     b ← 1
#     PARA i ← 1 HASTA n HACER
#       ESCRIBIR a
#       temp ← a + b
#       a ← b
#       b ← temp
#     FINPARA
#   FIN
# --------------------------------------------------------------------

n = int(input("Términos: "))

# Los dos primeros términos son 0 y 1.
a, b = 0, 1

for i in range(n):
    # end=" " deja un espacio en lugar de pasar a otra línea.
    print(a, end=" ")

    # Python calcula primero el lado derecho y después asigna los valores.
    # Por eso no necesitamos la variable temp del pseudocódigo.
    a, b = b, a + b


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   8
#
# SALIDA ESPERADA (Python 3.15.2)
#   Términos: 8
#   0 1 1 2 3 5 8 13
#
# RETO
#   Muestra también la suma de todos los términos.
# --------------------------------------------------------------------
