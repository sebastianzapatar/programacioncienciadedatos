# --------------------------------------------------------------------
# Clase 3 · Números impares con for
# Diapositiva: clases/clase-03-fundamentos.html#for
#
# QUÉ VAS A APRENDER
#   Recorrer números con range() y elegir los que cumplen una
#   condición.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/impares.py
# --------------------------------------------------------------------

n = 9

# range(1, n + 1) va de 1 a n. El valor final no se incluye.
for i in range(1, n + 1):
    # != significa "diferente de".
    # Si el residuo no es 0, el número es impar.
    if i % 2 != 0:
        print(i, end=" ")


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   1 3 5 7 9
#
# RETO
#   Muestra los números pares en lugar de los impares.
# --------------------------------------------------------------------
