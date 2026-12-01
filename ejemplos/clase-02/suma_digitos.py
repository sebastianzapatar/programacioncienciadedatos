# --------------------------------------------------------------------
# Clase 2 · Suma de los dígitos
# Diapositiva: clases/clase-02-algoritmos.html#digitos
#
# QUÉ VAS A APRENDER
#   Separar los dígitos de un número con % y //.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-02/suma_digitos.py
#
# PSEUDOCÓDIGO
#   ALGORITMO SumaDigitos
#   INICIO
#     LEER n
#     suma ← 0
#     MIENTRAS n > 0 HACER
#       digito ← n MOD 10
#       suma ← suma + digito
#       n ← n DIV 10
#     FINMIENTRAS
#     ESCRIBIR «La suma es:», suma
#   FIN
# --------------------------------------------------------------------

# Escribe un número entero positivo.
n = int(input("Número: "))
suma = 0

# En cada vuelta tomamos el último dígito y luego lo quitamos.
while n > 0:
    digito = n % 10  # residuo: en 2745, obtiene el 5
    suma = suma + digito
    n = n // 10      # división entera: 2745 se convierte en 274

print("La suma es:", suma)


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   2745
#
# SALIDA ESPERADA (Python 3.15.2)
#   Número: 2745
#   La suma es: 18
#
# RETO
#   Cambia el programa para que cuente cuántos dígitos tiene el
#   número.
# --------------------------------------------------------------------
