class Usuario:
    # Atributos
    nombre = "Sin nombre"
    apellidos = "Sin apellidos"
    edad = 0
    direccion = "Sin dirección"
    telefono = "Sin teléfono"

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

    def cerrar_sesion(self):
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")

class Usuario:
    # Atributos
    nombre = "Sin nombre"
    apellidos = "Sin apellidos"
    edad = 0
    direccion = "Sin dirección"
    telefono = "Sin teléfono"

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

    def cerrar_sesion(self):
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")

# Instanciación
usuario_1 = Usuario()

# Inicialización de datos
usuario_1.nombre = "Enrique"
usuario_1.apellidos = "Barros Fernández"
usuario_1.edad = 32
usuario_1.direccion = "C/Programación Fácil n.º 34"
usuario_1.telefono = "123456789"

# Instanciación
usuario_1 = Usuario()

# Inicialización de datos
usuario_1.nombre = "Enrique"
usuario_1.apellidos = "Barros Fernández"
usuario_1.edad = 32
usuario_1.direccion = "C/Programación Fácil n.º 34"
usuario_1.telefono = "123456789"

class Usuario:
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

    def cerrar_sesion(self):
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")

class Usuario:
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

    # Métodos
    def iniciar_sesion(self):
        print("El usuario ha iniciado sesión")

    def cerrar_sesion(self):
        print("El usuario ha cerrado sesión")

    def cambiar_nombre_perfil(self):
        print("Se cambió el nombre")

# Instancia
usuario_1 = Usuario("Enrique", 
                    "Barros Fernández",
                    32,
                    "C/Programación Fácil n.º 34", 
                    "123456789")

# Probamos un atributo
print(usuario_1.nombre)

# Instancia
usuario_1 = Usuario("Enrique", 
                    "Barros Fernández",
                    32,
                    "C/Programación Fácil n.º 34", 
                    "123456789")

# Probamos un atributo
print(usuario_1.nombre)

usuario_1 = Usuario(apellidos = "Barros Fernández",
                    edad = 32, 
                    direccion = "C/Programación Fácil n.º 34", 
                    telefono = "123456789", 
                    nombre = "Enrique")

usuario_1 = Usuario(apellidos = "Barros Fernández",
                    edad = 32, 
                    direccion = "C/Programación Fácil n.º 34", 
                    telefono = "123456789", 
                    nombre = "Enrique")

# Instancia
usuario_1 =Usuario(nombre = "Enrique")

# Instancia
usuario_1 =Usuario(nombre = "Enrique")

class Usuario:
    # Atributos de clase
    hora_ultimo_inicio = None

    # Atributos de instancia
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

class Usuario:
    # Atributos de clase
    hora_ultimo_inicio = None

    # Atributos de instancia
    def __init__(self, nombre, apellidos, edad, direccion, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.direccion = direccion
        self.telefono = telefono

# Estado inicial a los atributos de instancia
usuario_1 = Usuario("Enrique", 
                   "Barros Fernández",
                    32, 
                    "C/Programación Fácil n.º 34", 
                    "123456709")

# Reasignaciones
usuario_1.nombre = "Quique"
usuario_1.hora_ultimo_inicio  = ("20/12/2025")

# Probamos los atributos
print(usuario_1.nombre)
print(usuario_1.hora_ultimo_inicio)

# Estado inicial a los atributos de instancia
usuario_1 = Usuario("Enrique", 
                   "Barros Fernández",
                    32, 
                    "C/Programación Fácil n.º 34", 
                    "123456709")

# Reasignaciones
usuario_1.nombre = "Quique"
usuario_1.hora_ultimo_inicio  = ("20/12/2025")

# Probamos los atributos
print(usuario_1.nombre)
print(usuario_1.hora_ultimo_inicio)

def __init__(self, parametro_1, parametro_2, parametro_3, parametro_4, parametro_5):
    self.atributo_1 = parametro_1
    self.atributo_2 = parametro_2
    self.atributo_3 = parametro_3
    self.atributo_4 = parametro_4
    self.atributo_5 = parametro_5

def __init__(self, parametro_1, parametro_2, parametro_3, parametro_4, parametro_5):
    self.atributo_1 = parametro_1
    self.atributo_2 = parametro_2
    self.atributo_3 = parametro_3
    self.atributo_4 = parametro_4
    self.atributo_5 = parametro_5

class Usuario:
    # Atributos de instancia
    def __init__(self, nombre, apellidos, edad, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.telefono = telefono
        self.direccion = "Sin dirección"

class Usuario:
    # Atributos de instancia
    def __init__(self, nombre, apellidos, edad, telefono):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = edad
        self.telefono = telefono
        self.direccion = "Sin dirección"