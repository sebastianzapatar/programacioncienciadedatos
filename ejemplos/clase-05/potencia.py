# --------------------------------------------------------------------
# Clase 5 · Crear una función
# Diapositiva: clases/clase-05-funciones.html#definir
#
# QUÉ VAS A APRENDER
#   Definir funciones con y sin parámetros, y usarlas.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/potencia.py
# --------------------------------------------------------------------

# def crea la función, pero su código solo se ejecuta cuando la llamamos.
def saludo():
    return "Hola a todos"


# base y exponente son los parámetros: los datos que recibe la función.
def calculo_potencia(base, exponente):
    return base ** exponente


# Los paréntesis llaman la función. print() muestra lo que devuelve.
print(saludo())

# 2 y 3 son los argumentos: base recibe 2 y exponente recibe 3.
print(calculo_potencia(2, 3))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Hola a todos
#   8
#
# RETO
#   Crea una función que reciba un nombre y devuelva un saludo
#   personalizado.
# --------------------------------------------------------------------
