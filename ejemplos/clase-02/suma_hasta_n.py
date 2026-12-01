# --------------------------------------------------------------------
# Clase 2 · Suma de 1 a n
# Diapositiva: clases/clase-02-algoritmos.html#suma
#
# QUÉ VAS A APRENDER
#   Usar un ciclo while con un contador y un acumulador.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/suma_hasta_n.py
#
# PSEUDOCÓDIGO
#   ALGORITMO SumaHastaN
#   INICIO
#     LEER n
#     suma ← 0
#     i ← 1
#     MIENTRAS i ≤ n HACER
#       suma ← suma + i
#       i ← i + 1
#     FINMIENTRAS
#     ESCRIBIR «La suma es:», suma
#   FIN
# --------------------------------------------------------------------

n = int(input("n: "))

suma = 0  # acumulador: guarda la suma hasta el momento
i = 1     # contador: indica qué número vamos a sumar

# El ciclo se repite mientras i no pase de n.
while i <= n:
    suma = suma + i
    i = i + 1  # sin esta línea, el ciclo no terminaría

print("La suma es:", suma)


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   10
#
# SALIDA ESPERADA (Python 3.15.2)
#   n: 10
#   La suma es: 55
#
# RETO
#   Compara tu resultado con la fórmula n * (n + 1) // 2.
# --------------------------------------------------------------------
