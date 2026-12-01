# --------------------------------------------------------------------
# Clase 5 · Valores por defecto y argumentos con nombre
# Diapositiva: clases/clase-05-funciones.html#parametros
#
# QUÉ VAS A APRENDER
#   Usar valores por defecto y pasar los argumentos por posición o por
#   nombre.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-05/factura.py
# --------------------------------------------------------------------

# Si no indicas el IVA, la función usa 19.
def calcular_factura(valor_bien, iva=19):
    return valor_bien * (1 + iva / 100)


# round(valor, 2) redondea a dos decimales.
print(round(calcular_factura(200), 2))     # usa el IVA por defecto
print(round(calcular_factura(100, 8), 2))  # valor 100, IVA 8
print(round(calcular_factura(8, 100), 2))  # valor 8, IVA 100: no es lo mismo

# Si escribes los nombres, puedes cambiar el orden.
print(round(calcular_factura(iva=8, valor_bien=100), 2))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   238.0
#   108.0
#   16.0
#   108.0
#
# RETO
#   Agrega un parámetro descuento=0 y réstalo del valor antes de
#   aplicar el IVA.
# --------------------------------------------------------------------
