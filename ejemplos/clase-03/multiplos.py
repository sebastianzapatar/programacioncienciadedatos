# --------------------------------------------------------------------
# Clase 3 · Múltiplos de 5 con while
# Diapositiva: clases/clase-03-fundamentos.html#while
#
# QUÉ VAS A APRENDER
#   Contar hacia atrás con while.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/multiplos.py
# --------------------------------------------------------------------

i = 50

# El ciclo se repite mientras i sea 0 o mayor.
while i >= 0:
    # Si al dividir entre 5 sobra 0, i es múltiplo de 5.
    if i % 5 == 0:
        print(i, end=" ")

    # Está fuera del if: i debe disminuir en todas las vueltas.
    # Sin esta línea, el ciclo no terminaría.
    i = i - 1


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   50 45 40 35 30 25 20 15 10 5 0
#
# RETO
#   Muestra los múltiplos de 7, desde 70 hasta 0.
# --------------------------------------------------------------------
