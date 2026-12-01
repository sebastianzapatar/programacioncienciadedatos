# --------------------------------------------------------------------
# Clase 3 · Tabla de multiplicar
# Diapositiva: clases/clase-03-fundamentos.html#actividad
#
# QUÉ VAS A APRENDER
#   Construir una tabla con dos ciclos. Es el punto de partida de la
#   actividad.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/tabla.py
# --------------------------------------------------------------------

tam = 4

# i es la fila y j es la columna.
for i in range(1, tam + 1):
    for j in range(1, tam + 1):
        # "\t" es una tabulación: ayuda a alinear las columnas.
        print(i * j, end="\t")

    # Al terminar una fila, pasamos a la siguiente línea.
    print()


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   1	2	3	4
#   2	4	6	8
#   3	6	9	12
#   4	8	12	16
#
# RETO
#   Completa los cuatro puntos de la actividad de la clase.
# --------------------------------------------------------------------
