# --------------------------------------------------------------------
# Clase 6 · Herencia
# Diapositiva: clases/clase-06-poo.html#herencia
#
# QUÉ VAS A APRENDER
#   Crear una subclase que usa lo que tiene otra clase y agrega lo
#   suyo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-06/herencia.py
# --------------------------------------------------------------------

# Superclase: tiene lo que comparten todos los animales.
class Animal:
    def __init__(self, patas, tamaño):
        self.patas = patas
        self.tamaño = tamaño

    def nacer(self):
        print("El animal ha nacido")


# Subclase: entre paréntesis va la clase de la que hereda.
class Mamifero(Animal):
    def __init__(self, patas, tamaño, edad):
        # super() usa el constructor de Animal para guardar patas y tamaño.
        super().__init__(patas, tamaño)

        # edad es un atributo propio de Mamifero.
        self.edad = edad

    def lactar(self):
        # La comparación devuelve True o False.
        return self.edad < 5


lola = Mamifero(patas=4, tamaño=125, edad=12)
lola.nacer()          # método heredado
print(lola.lactar())  # método propio

# lola es un Mamifero y también es un Animal.
print(isinstance(lola, Animal))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   El animal ha nacido
#   False
#   True
#
# RETO
#   Crea una clase Ave que herede de Animal y tenga un método volar().
# --------------------------------------------------------------------
