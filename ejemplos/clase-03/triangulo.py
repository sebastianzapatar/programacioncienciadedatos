# --------------------------------------------------------------------
# Clase 3 · Triángulo con ciclos anidados
# Diapositiva: clases/clase-03-fundamentos.html#for
#
# QUÉ VAS A APRENDER
#   Usar un ciclo dentro de otro.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/triangulo.py
# --------------------------------------------------------------------

altura = 4

# El primer ciclo controla las filas: i vale 0, 1, 2 y 3.
for i in range(altura):
    # El segundo ciclo escribe i + 1 asteriscos en cada fila.
    for j in range(i + 1):
        print("*", end="")  # no pasa a otra línea

    # print() vacío pasa a la siguiente línea.
    print()


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   *
#   **
#   ***
#   ****
#
# RETO
#   Dibuja el triángulo al revés: empieza con 4 asteriscos y termina
#   con 1.
# --------------------------------------------------------------------
