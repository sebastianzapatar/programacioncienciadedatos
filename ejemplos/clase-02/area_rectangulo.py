# --------------------------------------------------------------------
# Clase 2 · Área de un rectángulo
# Diapositiva: clases/clase-02-algoritmos.html#rectangulo
#
# QUÉ VAS A APRENDER
#   Seguir los tres pasos básicos de un programa: leer datos, calcular
#   y mostrar el resultado.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/area_rectangulo.py
#
# PSEUDOCÓDIGO
#   ALGORITMO AreaRectangulo
#   INICIO
#     LEER base, altura
#     area ← base × altura
#     ESCRIBIR «El área es:», area
#   FIN
# --------------------------------------------------------------------

# LEER base, altura
# input() devuelve texto; float() lo convierte en un número decimal.
base = float(input("Base: "))
altura = float(input("Altura: "))

# area ← base × altura
area = base * altura

# ESCRIBIR el resultado
print("El área es:", area)


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   5
#   3
#
# SALIDA ESPERADA (Python 3.15.2)
#   Base: 5
#   Altura: 3
#   El área es: 15.0
#
# RETO
#   Calcula también el perímetro: 2 × (base + altura).
# --------------------------------------------------------------------
