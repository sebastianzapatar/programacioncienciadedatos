# --------------------------------------------------------------------
# Clase 6 · Caso: cuenta bancaria
# Diapositiva: clases/clase-06-poo.html#cuenta
#
# QUÉ VAS A APRENDER
#   Reunir constructor, herencia, métodos y validaciones en un caso
#   completo.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-06/cuenta_bancaria.py
# --------------------------------------------------------------------

class Persona:
    def __init__(self, nombres, apellidos):
        self.nombres = nombres
        self.apellidos = apellidos


# Un cliente es una persona que además tiene una cuenta.
class Cliente(Persona):
    # Si no indicas el balance, la cuenta empieza en 0.
    def __init__(self, nombres, apellidos, numero_cuenta, balance=0):
        super().__init__(nombres, apellidos)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    # __str__ define el texto que aparece al usar print(cliente).
    def __str__(self):
        return f"{self.nombres} {self.apellidos}: ${self.balance}"

    def depositar(self, monto):
        # Es lo mismo que: self.balance = self.balance + monto
        self.balance += monto

    def retirar(self, monto):
        # Solo retiramos si el dinero alcanza.
        if self.balance >= monto:
            self.balance -= monto
        else:
            print("Fondos insuficientes")


cliente = Cliente("Ana", "Vélez", "001")
cliente.depositar(50000)
cliente.retirar(80000)  # no alcanza: el balance no cambia
cliente.retirar(20000)  # sí alcanza: quedan 30000
print(cliente)          # usa __str__


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Fondos insuficientes
#   Ana Vélez: $30000
#
# RETO
#   Empieza la actividad: no permitas depósitos ni retiros menores o
#   iguales a 0.
# --------------------------------------------------------------------
