# --------------------------------------------------------------------
# Clase 3 · Entrada y salida de datos
# Diapositiva: clases/clase-03-fundamentos.html#entrada
#
# QUÉ VAS A APRENDER
#   Convertir en número el texto que devuelve input().
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/entrada.py
# --------------------------------------------------------------------

# input() siempre devuelve texto, aunque escribas un número.
dato = input("Ingrese un número: ")
print(type(dato))

# int() convierte ese texto en un número entero para poder hacer cuentas.
numero = int(dato)
print(type(numero))

# Dentro de las llaves también se puede hacer una operación.
print(f"El doble de {numero} es {numero * 2}")


# --------------------------------------------------------------------
# DATOS PARA PROBAR (escribe uno y pulsa Enter)
#   21
#
# SALIDA ESPERADA (Python 3.15.2)
#   Ingrese un número: 21
#   <class 'str'>
#   <class 'int'>
#   El doble de 21 es 42
#
# RETO
#   Cambia int() por float() y prueba con 2.5.
# --------------------------------------------------------------------
