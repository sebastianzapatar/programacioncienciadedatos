# --------------------------------------------------------------------
# Clase 3 · Variables y tipos de datos
# Diapositiva: clases/clase-03-fundamentos.html#variables
#
# QUÉ VAS A APRENDER
#   Crear variables y conocer su tipo con type().
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-03/variables.py
# --------------------------------------------------------------------

nombre_persona = "Juan"  # str: texto, siempre entre comillas
edad = 38                # int: número entero
estatura = 1.7           # float: número decimal, con punto y no con coma
vivo = True              # bool: True o False, con mayúscula inicial

# type() dice qué tipo de dato guarda cada variable.
print(type(nombre_persona))
print(type(edad))
print(type(estatura))
print(type(vivo))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   <class 'str'>
#   <class 'int'>
#   <class 'float'>
#   <class 'bool'>
#
# RETO
#   Crea una variable con tu ciudad y otra con tu promedio. ¿De qué
#   tipo son?
# --------------------------------------------------------------------
