def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre)

imprimir_nombre()

def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre)

imprimir_nombre()

Programación Fácil

print()

def imprimir_nombre():
    nombre = "Programación Fácil"

print(nombre)

def imprimir_nombre():
    nombre = "Programación Fácil"

print(nombre)

NameError: name 'nombre' is not defined.

print()

def funcion():
    a = 10
    b = "Hola"
    c = 10.56
  
    # Imprimir las variables locales
    print(locals())

funcion()

def funcion():
    a = 10
    b = "Hola"
    c = 10.56
  
    # Imprimir las variables locales
    print(locals())

funcion()

{'a': 10, 'b': 'Hola', 'c': 10.56}

nombre = "PCMaster"

def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre)

imprimir_nombre()

nombre = "PCMaster"

def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre)

imprimir_nombre()

Programación Fácil

nombre = "PCMaster"

def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre) # Variable local

imprimir_nombre() 
print(nombre) # Variable global

nombre = "PCMaster"

def imprimir_nombre():
    nombre = "Programación Fácil"
    print(nombre) # Variable local

imprimir_nombre() 
print(nombre) # Variable global

Programación Fácil
PCMaster

nombre = "Programación Fácil"
# Imprime el diccionario de espacio de nombres global
print(globals())

nombre = "Programación Fácil"
# Imprime el diccionario de espacio de nombres global
print(globals())

{'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': <_frozen_importlib_external.SourceFileLoader object at 0x000002B54B04BCB0>, '__spec__': None, '__annotations__': {}, '__builtins__': <module 'builtins' (built-in)>, '__file__': 'e:\\Cursos\\Libro\\test.py', '__cached__': None, 'nombre': 'Programación Fácil'}

{'__name__': '__main__', '__doc__': None, '__package__': None, '__loader__': <_frozen_importlib_external.SourceFileLoader object at 0x000002B54B04BCB0>, '__spec__': None, '__annotations__': {}, '__builtins__': <module 'builtins' (built-in)>, '__file__': 'e:\\Cursos\\Libro\\test.py', '__cached__': None, 'nombre': 'Programación Fácil'}

import random
print(random.__dict__)

import random
print(random.__dict__)

class Usuario:
  def __init__(self, nombre, apellido, edad):
      self.nombre = nombre
      self.apellido = apellido
      self.edad = edad

usuario1 = Usuario("Enrique", "Barros", 32)
usuario2 = Usuario("Elvira", "Gómez", 27)

# Definición de un atributo diferente a cada objeto
usuario1.correo = "[email protected]"
usuario2.telefono = "123456789"

print(vars(Usuario), "\n")
print(vars(usuario1))
print(vars(usuario2))

class Usuario:
  def __init__(self, nombre, apellido, edad):
      self.nombre = nombre
      self.apellido = apellido
      self.edad = edad

usuario1 = Usuario("Enrique", "Barros", 32)
usuario2 = Usuario("Elvira", "Gómez", 27)

# Definición de un atributo diferente a cada objeto
usuario1.correo = "[email protected]"
usuario2.telefono = "123456789"

print(vars(Usuario), "\n")
print(vars(usuario1))
print(vars(usuario2))

{'__module__': '__main__', '__init__': <function Usuario.__init__ at 0x0000025307A4D3A0>, '__dict__': <attribute '__dict__' of 'Usuario' objects>, '__weakref__': <attribute '__weakref__' of 'Usuario' objects>, '__doc__': None}

{'nombre': 'Enrique', 'apellido': 'Barros', 'edad': 32, 'correo': '[email protected]'}
{'nombre': 'Elvira', 'apellido': 'Gómez', 'edad': 27, 'telefono': '123456789'}

print(usuario2.__dict__)

print(usuario2.__dict__)

def funcion_externa():
    a = 10

    def funcion_interna():
        b = 20
        print(a, b)

    funcion_interna()

funcion_externa()

def funcion_externa():
    a = 10

    def funcion_interna():
        b = 20
        print(a, b)

    funcion_interna()

funcion_externa()

10 20

def funcion_externa():
    a = 10

    def funcion_interna():
        a = 100
        print(a)

    funcion_interna()

    print(a)

funcion_externa()

def funcion_externa():
    a = 10

    def funcion_interna():
        a = 100
        print(a)

    funcion_interna()

    print(a)

funcion_externa()

100
10

def funcion_externa():
    a = 10

    def funcion_interna():
        nonlocal a
        a = 100
        print(a)

    funcion_interna()

    print(a)


funcion_externa()

def funcion_externa():
    a = 10

    def funcion_interna():
        nonlocal a
        a = 100
        print(a)

    funcion_interna()

    print(a)


funcion_externa()

100
100

def funcion_externa():
    a = 10

    def funcion_interna():
        nonlocal b
        b = 100

def funcion_externa():
    a = 10

    def funcion_interna():
        nonlocal b
        b = 100

SyntaxError: no binding for nonlocal 'b' found

def funcion_externa():
    a = 10

    print(f"Alcance local: {locals()}")

    def funcion_interna():
        a = 100
        print(f"Alcance encerrado: {locals()}")

    funcion_interna()

funcion_externa()

def funcion_externa():
    a = 10

    print(f"Alcance local: {locals()}")

    def funcion_interna():
        a = 100
        print(f"Alcance encerrado: {locals()}")

    funcion_interna()

funcion_externa()

Alcance local: {'a': 10}
Alcance encerrado: {'a': 100}

print(__builtins__.__dict__)

print(__builtins__.__dict__)

print(vars(__builtins__))

print(vars(__builtins__))

if True:
    nombre = "Variable declarada."
print(nombre)

if True:
    nombre = "Variable declarada."
print(nombre)

Variable declarada.

if (true) {
    let nombre = "Nombre reasignado.";
}
console.log(nombre);

Uncaught ReferenceError: nombre is not defined

if (true) {
    var nombre = "Nombre reasignado.";
}
console.log(nombre);

Nombre reasignado.

nombre = "PCMaster" # Variable global
def imprimir_nombre():
    nombre = "Programación Fácil" # Variable local
    print(nombre)
imprimir_nombre() 
print(nombre)

nombre = "PCMaster" # Variable global
def imprimir_nombre():
    nombre = "Programación Fácil" # Variable local
    print(nombre)
imprimir_nombre() 
print(nombre)

Programación Fácil
PCMaster

nombre = "PCMaster"
def imprimir_nombre():
    global nombre
    nombre = "Programación Fácil"
    print(nombre)
imprimir_nombre() 
print(nombre)

nombre = "PCMaster"
def imprimir_nombre():
    global nombre
    nombre = "Programación Fácil"
    print(nombre)
imprimir_nombre() 
print(nombre)

Programación Fácil
Programación Fácil

print()

def funcion():
    global a
    a = 10
funcion()
print(a)

def funcion():
    global a
    a = 10
funcion()
print(a)

10

nombre = "PCMaster"
def imprimir_nombre():
    global nombre
    nombre = "Programación Fácil"
    print(nombre)

nombre = "PCMaster"
def imprimir_nombre():
    global nombre
    nombre = "Programación Fácil"
    print(nombre)

Using the global statement

var = 1
def foo():
    global var # [global-statement]
    var = 10
    print(var)
foo()
print(var)

var = 1
def foo():
    global var # [global-statement]
    var = 10
    print(var)
foo()
print(var)

10
10

var = 1
def foo():
    global var # [global-statement]
    var = 10
    print(var)
# No se llama a la función foo()
print(var)

var = 1
def foo():
    global var # [global-statement]
    var = 10
    print(var)
# No se llama a la función foo()
print(var)

1

var = 1

def foo():
    print(var)
    return 10

var = foo()
print(var)

var = 1

def foo():
    print(var)
    return 10

var = foo()
print(var)

1
10

from math import acos

print(dir())

from math import acos

print(dir())

['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'acos']

import random

aleatorio = random.randint(10,60)
print(dir())

import random

aleatorio = random.randint(10,60)
print(dir())

['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__','aleatorio', 'random']

def prueba():
    variable_prueba = None
    print(dir())

prueba()

def prueba():
    variable_prueba = None
    print(dir())

prueba()

['variable_prueba']

import math

espacio_nombres = dir()

if 'math' in espacio_nombres:
    print('math está en el espacio de nombres.')
else:
    print('math no está en el espacio de nombres.')

import math

espacio_nombres = dir()

if 'math' in espacio_nombres:
    print('math está en el espacio de nombres.')
else:
    print('math no está en el espacio de nombres.')

math está en el espacio de nombres.