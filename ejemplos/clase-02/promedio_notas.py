# --------------------------------------------------------------------
# Clase 2 · Promedio y aprobados
# Diapositiva: clases/clase-02-algoritmos.html#notas
#
# QUÉ VAS A APRENDER
#   Leer varios datos en un ciclo, acumular su suma y contar los que
#   cumplen una condición.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/promedio_notas.py
#
# PSEUDOCÓDIGO
#   ALGORITMO PromedioNotas
#   INICIO
#     LEER n
#     suma ← 0
#     aprob ← 0
#     PARA i ← 1 HASTA n HACER
#       LEER nota
#       suma ← suma + nota
#       SI nota ≥ 3.0 ENTONCES
#         aprob ← aprob + 1
#       FINSI
#     FINPARA
#     ESCRIBIR «Promedio:», suma / n
#     ESCRIBIR «Aprobados:», aprob
#   FIN
# --------------------------------------------------------------------

n = int(input("Cantidad: "))   # debe ser mayor que 0

suma = 0   # acumula las notas
aprob = 0  # cuenta los aprobados

# range(n) hace que el ciclo se repita n veces.
for i in range(n):
    nota = float(input("Nota: "))
    suma = suma + nota

    # Solo suma 1 si la nota es 3.0 o mayor.
    if nota >= 3.0:
        aprob = aprob + 1

# Estas líneas están fuera del ciclo: se ejecutan una sola vez, al final.
print("Promedio:", suma / n)
print("Aprobados:", aprob)


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   3
#   4.0
#   2.5
#   4.0
#
# SALIDA ESPERADA (Python 3.15.2)
#   Cantidad: 3
#   Nota: 4.0
#   Nota: 2.5
#   Nota: 4.0
#   Promedio: 3.5
#   Aprobados: 2
#
# RETO
#   Muestra un aviso si la cantidad es 0 o menor, en vez de calcular
#   el promedio.
# --------------------------------------------------------------------
