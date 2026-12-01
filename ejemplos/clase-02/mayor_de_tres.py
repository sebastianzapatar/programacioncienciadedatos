# --------------------------------------------------------------------
# Clase 2 · El mayor de tres números
# Diapositiva: clases/clase-02-algoritmos.html#mayor
#
# QUÉ VAS A APRENDER
#   Guardar el mayor valor encontrado y actualizarlo al comparar.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/mayor_de_tres.py
#
# PSEUDOCÓDIGO
#   ALGORITMO MayorDeTres
#   INICIO
#     LEER a, b, c
#     mayor ← a
#     SI b > mayor ENTONCES
#       mayor ← b
#     FINSI
#     SI c > mayor ENTONCES
#       mayor ← c
#     FINSI
#     ESCRIBIR «El mayor es:», mayor
#   FIN
# --------------------------------------------------------------------

# Python permite asignar varias variables en una sola línea.
a, b, c = 8, 15, 11

# Al empezar, suponemos que a es el mayor.
mayor = a

# Si b supera al mayor que tenemos, lo reemplaza.
if b > mayor:
    mayor = b

# Hacemos lo mismo con c. Este if se revisa siempre,
# aunque el anterior se haya cumplido.
if c > mayor:
    mayor = c

print("El mayor es:", mayor)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   El mayor es: 15
#
# RETO
#   Pide los tres números con input() y prueba con números iguales.
# --------------------------------------------------------------------
