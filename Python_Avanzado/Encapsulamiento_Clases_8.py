class Usuario:
    def __init__(self, id, nombre, apellidos):
        self.id = id # Público
        self._nombre = nombre # Protegido
        self.__apellidos = apellidos # Privado

class Usuario:
    def __init__(self, id, nombre, apellidos):
        self.id = id # Público
        self._nombre = nombre # Protegido
        self.__apellidos = apellidos # Privado

class Usuario:
    id = 1 # Público
# Accedemos al atributo público
Usuario.id = 1000
# Instanciamos un objeto
usuario_1 = Usuario()
# Comprobamos el valor de id
print(usuario_1.id)

class Usuario:
    id = 1 # Público
# Accedemos al atributo público
Usuario.id = 1000
# Instanciamos un objeto
usuario_1 = Usuario()
# Comprobamos el valor de id
print(usuario_1.id)

class Usuario:
  def __init__(self, id, nombre, apellidos):
      self.id = id # Público
      self._nombre = nombre # Protegido
      self.__apellidos = apellidos # Privado

class Usuario:
  def __init__(self, id, nombre, apellidos):
      self.id = id # Público
      self._nombre = nombre # Protegido
      self.__apellidos = apellidos # Privado

usuario_1 = Usuario(1, "Enrique", "Barros Fernández")
print(usuario_1.id)

usuario_1 = Usuario(1, "Enrique", "Barros Fernández")
print(usuario_1.id)

print(usuario_1._nombre)

print(usuario_1._nombre)

print(usuario_1.__apellidos)

print(usuario_1.__apellidos)

_KT = TypeVar("_KT")
_VT = TypeVar("_VT")
_S = TypeVar("_S")
_T1 = TypeVar("_T1")
_T2 = TypeVar("_T2")
_T3 = TypeVar("_T3")

_KT = TypeVar("_KT")
_VT = TypeVar("_VT")
_S = TypeVar("_S")
_T1 = TypeVar("_T1")
_T2 = TypeVar("_T2")
_T3 = TypeVar("_T3")

class Usuario:
  def __init__(self, id, nombre, apellidos):
      # Miembros públicos
      self.id = id
      self.nombre = nombre
      # Miembro privado
      self.__apellidos = apellidos
  
  # Método público de instancia
  def muestra_apellidos(self):
      #__apellidos es accesible dentro de la clase
      print(f"Los apellidos son: {self.__apellidos}.")

usuario_1 = Usuario(1, "Enrique", "Barros Fernández")
usuario_1.muestra_apellidos()

class Usuario:
  def __init__(self, id, nombre, apellidos):
      # Miembros públicos
      self.id = id
      self.nombre = nombre
      # Miembro privado
      self.__apellidos = apellidos
  
  # Método público de instancia
  def muestra_apellidos(self):
      #__apellidos es accesible dentro de la clase
      print(f"Los apellidos son: {self.__apellidos}.")

usuario_1 = Usuario(1, "Enrique", "Barros Fernández")
usuario_1.muestra_apellidos()

self.__apellidos = apellidos

self.__apellidos = apellidos

__apellidos

__apellidos

__Clase_miembro

__Clase_miembro

print(usuario_1.__apellidos)

print(usuario_1.__apellidos)

AttributeError: 'Usuario' object has no attribute '__apellidos'

print(dir(usuario_1))

print(dir(usuario_1))

['_Usuario__apellidos', '__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', 'nombre']

class Usuario:
    def __init__(self, nombre, apellidos):
        # Miembro público
        self.nombre = nombre
        # Miembro privado
        self.__apellidos = apellidos

usuario_1 = Usuario("Enrique", "Barros Fernández")

print(usuario_1._Usuario__apellidos)

class Usuario:
    def __init__(self, nombre, apellidos):
        # Miembro público
        self.nombre = nombre
        # Miembro privado
        self.__apellidos = apellidos

usuario_1 = Usuario("Enrique", "Barros Fernández")

print(usuario_1._Usuario__apellidos)

Barros Fernández

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.__edad = edad

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def mostrar_edad(self):
        print(f"Tengo {self.__edad} años.")

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.__edad = edad

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def mostrar_edad(self):
        print(f"Tengo {self.__edad} años.")

perro_1 = Perro("Chester", 3, "Husky")

perro_1.mostrar_edad()

perro_1 = Perro("Chester", 3, "Husky")

perro_1.mostrar_edad()

AttributeError: 'Perro' object has no attribute '_Perro__edad'

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def mostrar_edad(self):
        print(f"Tengo {self._edad} años.")

perro_1 = Perro("Chester", 3, "Husky")

perro_1.mostrar_edad()

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self._edad = edad

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

    def mostrar_edad(self):
        print(f"Tengo {self._edad} años.")

perro_1 = Perro("Chester", 3, "Husky")

perro_1.mostrar_edad()

Tengo 3 años.

print(perro_1._edad)

print(perro_1._edad)

3

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def _mostrar_edad(self):
        print(f"Tengo {self.edad} años.")

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def _mostrar_edad(self):
        print(f"Tengo {self.edad} años.")

class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza

def __mostrar_edad(self):
    print(f"Tengo {self.edad} años.")

def __mostrar_edad(self):
    print(f"Tengo {self.edad} años.")

_Clase__método

_Clase__método

animal_1 = Animal("Chester", 3)

animal_1._Animal__mostrar_edad()

animal_1 = Animal("Chester", 3)

animal_1._Animal__mostrar_edad()

Tengo 3 años.

class Persona:
    def __init__(self, nombre, edad, altura_cm):
        self.nombre = nombre
        self.edad = edad
        self.altura_cm = altura_cm

    # Calcula y devuelve la altura en metros
    def __calcular_altura_metros(self):
        return self.altura_cm / 100
    
    # Método público para mostrar los resultados
    def obtener_altura_metros(self):
        altura_metros = self.__calcular_altura_metros()
        print(f"La altura de {self.nombre} es de {altura_metros} metros.")

# Ejemplo de uso
persona = Persona("Ana", 30, 170)
persona.obtener_altura_metros()

class Persona:
    def __init__(self, nombre, edad, altura_cm):
        self.nombre = nombre
        self.edad = edad
        self.altura_cm = altura_cm

    # Calcula y devuelve la altura en metros
    def __calcular_altura_metros(self):
        return self.altura_cm / 100
    
    # Método público para mostrar los resultados
    def obtener_altura_metros(self):
        altura_metros = self.__calcular_altura_metros()
        print(f"La altura de {self.nombre} es de {altura_metros} metros.")

# Ejemplo de uso
persona = Persona("Ana", 30, 170)
persona.obtener_altura_metros()

La altura de Ana es de 1.7 metros.

class Usuario:
    def __init__(self, id, nombre, edad):
        self.id = id
        self.nombre = nombre
        self.__edad = edad

    # Getter
    def obtener_edad(self):
        return self.__edad
    
    # Setter
    def establecer_edad(self, edad):
        self.__edad = edad

class Usuario:
    def __init__(self, id, nombre, edad):
        self.id = id
        self.nombre = nombre
        self.__edad = edad

    # Getter
    def obtener_edad(self):
        return self.__edad
    
    # Setter
    def establecer_edad(self, edad):
        self.__edad = edad

usuario_1 = Usuario(1, "Enrique", 32)

# Almacenamos el valor de retorno
edad = usuario_1.obtener_edad()

print(edad)

usuario_1 = Usuario(1, "Enrique", 32)

# Almacenamos el valor de retorno
edad = usuario_1.obtener_edad()

print(edad)

32

usuario_1 = Usuario(1, "Enrique", 32)

# Establece una edad
usuario_1.establecer_edad(25)

# Obtenemos la edad
print(usuario_1.obtener_edad())

usuario_1 = Usuario(1, "Enrique", 32)

# Establece una edad
usuario_1.establecer_edad(25)

# Obtenemos la edad
print(usuario_1.obtener_edad())

25