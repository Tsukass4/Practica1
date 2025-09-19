import b
import c
import d

def muestra_datos_comun(self):
    print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
    print("El ID de usuario es: " + self.nid + ".")
    print("El alias del usuario es: " + self.alias + ".")


usuario1=b.Usuarios("001", "raulito43", "Raúl", "Fernández Gomila")

usuario2=c.UsuariosPremium("002", "PdePython", "Paula", "Vega García",  10, 500)

usuario3=d.UsuariosPremiumPlus("003", "BreakTheSystem", "Anonymous", "Anonymous Anonymous", 25, 1500)

print("\nDATOS USUARIO 1 - Usuarios")
usuario1.muestra_datos()
print("\nDATOS USUARIO 2 - UsuariosPremium")
usuario2.muestra_datos()
print("\nDATOS USUARIO 3 - UsuariosPremiumPlus")
usuario3.muestra_datos()

import b
import c
import d

def muestra_datos_comun(self):
    print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
    print("El ID de usuario es: " + self.nid + ".")
    print("El alias del usuario es: " + self.alias + ".")


usuario1=b.Usuarios("001", "raulito43", "Raúl", "Fernández Gomila")

usuario2=c.UsuariosPremium("002", "PdePython", "Paula", "Vega García",  10, 500)

usuario3=d.UsuariosPremiumPlus("003", "BreakTheSystem", "Anonymous", "Anonymous Anonymous", 25, 1500)

print("\nDATOS USUARIO 1 - Usuarios")
usuario1.muestra_datos()
print("\nDATOS USUARIO 2 - UsuariosPremium")
usuario2.muestra_datos()
print("\nDATOS USUARIO 3 - UsuariosPremiumPlus")
usuario3.muestra_datos()

class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")

class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")

import b

class UsuariosPremium(b.Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        super().__init__(nid, alias, nombre, apellidos)

    def muestra_datos(self):
        super().muestra_datos()
        print("Tienes ", self.puntos_premios, " puntos para canjear en premios.")
        print("Tienes ", self.participacion_sorteos, " puntos para participar en sorteos.")

    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10

import b

class UsuariosPremium(b.Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        super().__init__(nid, alias, nombre, apellidos)

    def muestra_datos(self):
        super().muestra_datos()
        print("Tienes ", self.puntos_premios, " puntos para canjear en premios.")
        print("Tienes ", self.participacion_sorteos, " puntos para participar en sorteos.")

    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10

import c

class UsuariosPremiumPlus(c.UsuariosPremium):
    participacion_sorteos = 25

    def muestra_datos(self):
        super().muestra_datos()
        print("El tipo de usuario es: ", c.UsuariosPremium.tipo_usuario)

import c

class UsuariosPremiumPlus(c.UsuariosPremium):
    participacion_sorteos = 25

    def muestra_datos(self):
        super().muestra_datos()
        print("El tipo de usuario es: ", c.UsuariosPremium.tipo_usuario)