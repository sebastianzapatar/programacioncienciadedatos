# --------------------------------------------------------------------
# Clase 2 · Validar una entrada
# Diapositiva: clases/clase-02-algoritmos.html#validar
#
# QUÉ VAS A APRENDER
#   Pedir un dato hasta que sea válido, con while True y break.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/validar_nota.py
#
# PSEUDOCÓDIGO
#   ALGORITMO ValidarNota
#   INICIO
#     REPETIR
#       ESCRIBIR «Ingrese nota (0 a 5):»
#       LEER nota
#     HASTA QUE nota ≥ 0 Y nota ≤ 5
#     ESCRIBIR «Nota válida:», nota
#   FIN
# --------------------------------------------------------------------

# Python no tiene REPETIR…HASTA QUE
# while True se repite hasta encontrar un break.
while True:
    nota = float(input("Nota (0 a 5): "))

    # Python permite escribir las dos comparaciones juntas.
    if 0 <= nota <= 5:
        break  # la nota es válida: salimos del ciclo

print("Nota válida:", nota)


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   7
#   -1
#   4.5
#
# SALIDA ESPERADA (Python 3.15.2)
#   Nota (0 a 5): 7
#   Nota (0 a 5): -1
#   Nota (0 a 5): 4.5
#   Nota válida: 4.5
#
# RETO
#   Cuenta los intentos y muéstralos al final.
# --------------------------------------------------------------------
