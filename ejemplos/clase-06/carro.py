# --------------------------------------------------------------------
# Clase 6 · Nuestra primera clase
# Diapositiva: clases/clase-06-poo.html#clase
#
# QUÉ VAS A APRENDER
#   Crear una clase con atributos y métodos, y usarla para crear
#   objetos.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-06/carro.py
# --------------------------------------------------------------------

# La clase es el molde. Por convención, su nombre empieza con mayúscula.
class Carro:
    """Representa un carro."""

    # __init__ se ejecuta al crear un carro y guarda sus datos iniciales.
    # self es el objeto que se está usando.
    def __init__(self, marca, color, placa):
        self.marca = marca
        self.color = color
        self.placa = placa

    # Un método es una función de la clase. Su primer parámetro es self.
    def encender(self):
        print(f"{self.marca} {self.color}: encendido")

    def mover(self, metros):
        print(f"{self.placa} se movió {metros} metros")


# Creamos dos objetos. Cada uno guarda sus propios datos.
automovil = Carro(marca="Renault", color="verde", placa="ABC123")
camion = Carro("Kenworth", "rojo", "XYZ789")

# Al llamar un método no escribimos self: Python lo envía por nosotros.
automovil.encender()
camion.mover(150)

# También podemos consultar un atributo.
print(automovil.color)


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Renault verde: encendido
#   XYZ789 se movió 150 metros
#   verde
#
# RETO
#   Agrega un atributo kilometraje y haz que mover() lo aumente.
# --------------------------------------------------------------------
