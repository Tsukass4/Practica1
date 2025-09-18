class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Medico:
    def __init__(self, nombre):
        self.nombre = nombre
        self.profesion = "médico"
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Medico:
    def __init__(self, nombre):
        self.nombre = nombre
        self.profesion = "médico"
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    def __init__(self, nombre):
        super().__init__(nombre, "médico")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    def __init__(self, nombre):
        super().__init__(nombre, "médico")

class Medico(Ciudadano):

class Medico(Ciudadano):

super().__init__()

super().__init__()

def __init__(self, nombre):
    super().__init__(nombre, "médico")

def __init__(self, nombre):
    super().__init__(nombre, "médico")

def __init__(self, nombre):

def __init__(self, nombre):

medico_1 = Medico("Ana")
print(medico_1.profesion)

medico_1 = Medico("Ana")
print(medico_1.profesion)

super().__init__(nombre, "médico")

super().__init__(nombre, "médico")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    pass
medico_1 = Medico("Ana", "médico")
print(medico_1.profesion)

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    pass
medico_1 = Medico("Ana", "médico")
print(medico_1.profesion)

persona1 = Ciudadano("Julia", "informática")
persona2 = Medico("Raúl")

persona1 = Ciudadano("Julia", "informática")
persona2 = Medico("Raúl")

class Medico(Ciudadano): 
    def __init__(self, nombre, profesion):
        super().__init__(nombre, profesion)
persona2 = Medico("Raúl", "cirujano")

class Medico(Ciudadano): 
    def __init__(self, nombre, profesion):
        super().__init__(nombre, profesion)
persona2 = Medico("Raúl", "cirujano")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano): 
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano): 
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion

class Policia(Ciudadano): 
    def __init__(self, nombre):
        super().__init__(nombre, "policía")

class Policia(Ciudadano): 
    def __init__(self, nombre):
        super().__init__(nombre, "policía")

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    def __init__(self, nombre):
        super().__init__(nombre, "médico")
class Policia(Ciudadano): 
    def __init__(self, nombre): 
        super().__init__(nombre, "policía")
persona1 = Ciudadano("Julia", "informática")
persona2 = Medico("Raúl")
persona3 = Policia("Raquel")
persona1.saludar()
persona2.saludar()
persona3.saludar()

class Ciudadano:
    def __init__(self, nombre, profesion):
        self.nombre = nombre
        self.profesion = profesion
    def saludar(self):
        print(f"Hola, soy {self.nombre}. Mi profesión es {self.profesion}.")
class Medico(Ciudadano):
    def __init__(self, nombre):
        super().__init__(nombre, "médico")
class Policia(Ciudadano): 
    def __init__(self, nombre): 
        super().__init__(nombre, "policía")
persona1 = Ciudadano("Julia", "informática")
persona2 = Medico("Raúl")
persona3 = Policia("Raquel")
persona1.saludar()
persona2.saludar()
persona3.saludar()

Hola, soy Julia. Mi profesión es informática.
Hola, soy Raúl. Mi profesión es médico.
Hola, soy Raquel. Mi profesión es policía.