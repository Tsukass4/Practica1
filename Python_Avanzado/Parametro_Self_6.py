# Métodos
def iniciar_sesion(self):
    print("El usuario ha iniciado sesión")

def cerrar_sesion(self):
    print("El usuario ha cerrado sesión")

def cambiar_nombre_perfil(self):
    print("Se cambió el nombre")

# Métodos
def iniciar_sesion(self):
    print("El usuario ha iniciado sesión")

def cerrar_sesion(self):
    print("El usuario ha cerrado sesión")

def cambiar_nombre_perfil(self):
    print("Se cambió el nombre")

. . .

    def cerrar_sesion():
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")
        
    . . .

usuario_1.cerrar_sesion()

. . .

    def cerrar_sesion():
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")
        
    . . .

usuario_1.cerrar_sesion()

# Instancias
usuario_1 = Usuario("Enrique", "Barros Fernández",
                     32, "C/Programación Fácil n.º 34", 
                     "123456789")
usuario_2 = Usuario("Adriana", "Barca López",
                     28, "Sin dirección", 
                     "987654321")

# Instancias
usuario_1 = Usuario("Enrique", "Barros Fernández",
                     32, "C/Programación Fácil n.º 34", 
                     "123456789")
usuario_2 = Usuario("Adriana", "Barca López",
                     28, "Sin dirección", 
                     "987654321")

Usuario.iniciar_sesion(usuario_2)

Usuario.iniciar_sesion(usuario_2)

usuario_2.iniciar_sesion()

usuario_2.iniciar_sesion()

def __init__(objeto, color, longitud_metros, ruedas):
    objeto.color = color
    objeto.longitud_metros = longitud_metros
    objeto.ruedas = ruedas

def __init__(objeto, color, longitud_metros, ruedas):
    objeto.color = color
    objeto.longitud_metros = longitud_metros
    objeto.ruedas = ruedas

class Usuario:
    # Atributos de instancia
    def __init__(self, nombre, apellidos, 
                edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

# Instancias
usuario_1 = Usuario("Enrique", "Barros Fernández",
                    32, "C/Programación Fácil n.º 34", 
                    "123456789")
usuario_2 = Usuario("Adriana", "Barca López",
                    28, "Sin dirección", 
                    "987654321")

class Usuario:
    # Atributos de instancia
    def __init__(self, nombre, apellidos, 
                edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

# Instancias
usuario_1 = Usuario("Enrique", "Barros Fernández",
                    32, "C/Programación Fácil n.º 34", 
                    "123456789")
usuario_2 = Usuario("Adriana", "Barca López",
                    28, "Sin dirección", 
                    "987654321")

def iniciar_sesion(self):
    print(f"El usuario {nombre} ha iniciado sesión")

def iniciar_sesion(self):
    print(f"El usuario {nombre} ha iniciado sesión")

usuario_1.iniciar_sesion()

usuario_1.iniciar_sesion()

def iniciar_sesion(self):
    print(f"El usuario {self.nombre} ha iniciado sesión")

def iniciar_sesion(self):
    print(f"El usuario {self.nombre} ha iniciado sesión")

usuario_1.iniciar_sesion()
usuario_2.iniciar_sesion()

usuario_1.iniciar_sesion()
usuario_2.iniciar_sesion()

El usuario Enrique ha iniciado sesión
El usuario Adriana ha iniciado sesión