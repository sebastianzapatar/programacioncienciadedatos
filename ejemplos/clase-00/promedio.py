# --------------------------------------------------------------------
# Clase 0 · Promedio de un grupo
# Diapositiva: clases/clase-00-inicio.html#python-en-accion
#
# QUÉ VAS A APRENDER
#   Guardar varias notas en una lista, calcular su promedio y contar
#   cuántas aprueban.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-00/promedio.py
# --------------------------------------------------------------------

# Una lista guarda varios valores en una sola variable.
notas = [4.2, 3.5, 4.7, 2.9, 4.0]

# sum() suma los valores y len() cuenta cuántos hay.
promedio = sum(notas) / len(notas)

# La f antes de las comillas permite poner variables entre llaves.
# :.2f muestra el número con dos decimales.
print(f"Promedio del grupo: {promedio:.2f}")

# n >= 3 da True o False. Al sumar, True vale 1 y False vale 0:
# por eso el resultado es la cantidad de notas aprobadas.
print(f"Aprobados: {sum(n >= 3 for n in notas)} de {len(notas)}")


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Promedio del grupo: 3.86
#   Aprobados: 4 de 5
#
# RETO
#   Agrega dos notas a la lista. ¿Cómo cambian el promedio y los
#   aprobados?
# --------------------------------------------------------------------
