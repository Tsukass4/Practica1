titulo = "Python: el poder de los objetos."

print(len(titulo))

titulo = "Python: el poder de los objetos."

print(len(titulo))

32

numeros = (10, 50, 345, 43)

print(len(numeros))

numeros = (10, 50, 345, 43)

print(len(numeros))

4

usuario = {
    "nombre" : "Enrique",
    "apellidos" : "Barros Fernández"
}

print(len(usuario))

usuario = {
    "nombre" : "Enrique",
    "apellidos" : "Barros Fernández"
}

print(len(usuario))

2

class Animal:
    def hablar(self):
        print("Soy un animal")

class Perro(Animal):
    def hablar(self):
        print("Woof!")

class Gato(Animal):
    def hablar(self):
        print("Meow!")

animal = Animal()
perro = Perro()
gato = Gato()

animal.hablar()
perro.hablar()
gato.hablar()

class Animal:
    def hablar(self):
        print("Soy un animal")

class Perro(Animal):
    def hablar(self):
        print("Woof!")

class Gato(Animal):
    def hablar(self):
        print("Meow!")

animal = Animal()
perro = Perro()
gato = Gato()

animal.hablar()
perro.hablar()
gato.hablar()

Soy un animal
Woof!
Meow!

class Animal:
    def hablar(self):
        print("Soy un animal")

class Perro(Animal):
    def hablar(self):
        print("Woof!")

class Gato(Animal):
    def hablar(self):
        print("Meow!")

animal = Animal()
perro = Perro()
gato = Gato()

def dar_voz(objeto):
    objeto.hablar()

dar_voz(animal)
dar_voz(perro)
dar_voz(gato)

class Animal:
    def hablar(self):
        print("Soy un animal")

class Perro(Animal):
    def hablar(self):
        print("Woof!")

class Gato(Animal):
    def hablar(self):
        print("Meow!")

animal = Animal()
perro = Perro()
gato = Gato()

def dar_voz(objeto):
    objeto.hablar()

dar_voz(animal)
dar_voz(perro)
dar_voz(gato)

Soy un animal
Woof!
Meow!

# Función con 4 parámetros
def multiplicacion(a, b, c, d):
    print(a * b * c * d)

multiplicacion(10, 2, 3, 6)

# Funcion con 2 parámetros
def multiplicacion(a, b):
    print(a * b)

multiplicacion(5, 7)

# Función con 4 parámetros
def multiplicacion(a, b, c, d):
    print(a * b * c * d)

multiplicacion(10, 2, 3, 6)

# Funcion con 2 parámetros
def multiplicacion(a, b):
    print(a * b)

multiplicacion(5, 7)

360
35

def multiplicacion(a, b, c, d):
    print(a * b * c * d)

# Funcion con 2 parámetros
def multiplicacion(a, b):
    print(a * b)

multiplicacion(10, 2, 3, 6)

def multiplicacion(a, b, c, d):
    print(a * b * c * d)

# Funcion con 2 parámetros
def multiplicacion(a, b):
    print(a * b)

multiplicacion(10, 2, 3, 6)

TypeError: multiplicacion() takes 2 positional arguments but 4 were given

for i in range(3):
    print(i)

for i in range(3):
    print(i)

0
1
2

for i in range(3, 7):
    print(i)

for i in range(3, 7):
    print(i)

3
4
5
6

for i in range(3, 35, 7):
    print(i)

for i in range(3, 35, 7):
    print(i)

3
10
17
24
31

def multiplicacion(a, b, c=None, d=None):
    if c is not None:
        if d is not None:
            print(a * b * c * d)
        else:
            print(a * b * c)
    else:
        print(a * b)

multiplicacion(45, 34)
multiplicacion(45, 34, 56)
multiplicacion(10, 2, 3, 6)

def multiplicacion(a, b, c=None, d=None):
    if c is not None:
        if d is not None:
            print(a * b * c * d)
        else:
            print(a * b * c)
    else:
        print(a * b)

multiplicacion(45, 34)
multiplicacion(45, 34, 56)
multiplicacion(10, 2, 3, 6)

1530
85680
360

print()

print(*objects, sep=' ', end='\n', file=None, flush=False)

print(*objects, sep=' ', end='\n', file=None, flush=False)

print()