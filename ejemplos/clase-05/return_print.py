# --------------------------------------------------------------------
# Clase 5 · La diferencia entre return y print
# Diapositiva: clases/clase-05-funciones.html#return
#
# QUÉ VAS A APRENDER
#   Diferenciar entre mostrar un valor y devolverlo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/return_print.py
# --------------------------------------------------------------------

# Muestra el resultado, pero no lo devuelve.
def con_print(x):
    print(x * 2)


# Devuelve el resultado, pero no lo muestra.
def con_return(x):
    return x * 2


a = con_print(5)   # muestra 10, pero a queda con el valor None
b = con_return(5)  # no muestra nada, pero b queda con el valor 10

print("a =", a)
print("b =", b)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   10
#   a = None
#   b = 10
#
# RETO
#   Intenta calcular a + 1 y b + 1. ¿Cuál funciona y por qué?
# --------------------------------------------------------------------
