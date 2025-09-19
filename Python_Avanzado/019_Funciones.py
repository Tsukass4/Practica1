def nombre_función(parámetros):
    # bloque de código
    expresión de retorno

def nombre_función(parámetros):
    # bloque de código
    expresión de retorno

def funcion():
    print("¿Me has llamado?")

def funcion():
    print("¿Me has llamado?")

funcion()

funcion()

¿Me has llamado?

def funcion():

def funcion():

IndentationError: expected an indented block after function definition on line X

def funcion():
    pass

def funcion():
    pass

def funcion():
    """Añadir código más adelante."""

def funcion():
    """Añadir código más adelante."""

def suma(a, b):
    print(a + b)

suma(10,56)

def suma(a, b):
    print(a + b)

suma(10,56)

66

def suma(a, b):
    print(a + b)

resultado = suma(10,56)


print(f"El resultado es: {resultado}.")

def suma(a, b):
    print(a + b)

resultado = suma(10,56)


print(f"El resultado es: {resultado}.")

None

def suma(a, b):
    return a + b

resultado = suma(10,56)

print(f"El resultado es: {resultado}.")

def suma(a, b):
    return a + b

resultado = suma(10,56)

print(f"El resultado es: {resultado}.")

El resultado es: 66.

def suma(a,b):
    return a + b

resultado = suma(10,56)

def suma(a,b):
    return a + b

resultado = suma(10,56)

def suma(a,b):
    return a + b

resultado = suma(b=56, a=10)

print(resultado)

def suma(a,b):
    return a + b

resultado = suma(b=56, a=10)

print(resultado)

66

def suma(a=10,b):

def suma(a=10,b):

SyntaxError: parameter without a default follows parameter with a default

def suma(a,b=56):
    return a + b

resultado = suma(10)

print(f"El resultado es: {resultado}.")

def suma(a,b=56):
    return a + b

resultado = suma(10)

print(f"El resultado es: {resultado}.")

El resultado es: 66.

resultado = suma(10,103)

resultado = suma(10,103)

El resultado es: 113.

resultado = suma(b=10,a=103)

resultado = suma(b=10,a=103)

def crear_lista(*args):
    # Creamos una lista vacía.
    lista = []

    # Añadimos los datos a la lista.
    for dato in args:
        lista.append(dato)

    return lista

# Llamamos a la función.
llamada = crear_lista(7,45,32,134,563,23)

# Imprimimos la lista.
print("Los valores en la lista son:", llamada)

def crear_lista(*args):
    # Creamos una lista vacía.
    lista = []

    # Añadimos los datos a la lista.
    for dato in args:
        lista.append(dato)

    return lista

# Llamamos a la función.
llamada = crear_lista(7,45,32,134,563,23)

# Imprimimos la lista.
print("Los valores en la lista son:", llamada)

Los valores en la lista son: [7, 45, 32, 134, 563, 23]

· · · Resto código · · ·

# Llamamos a la función.
llamada_1 = crear_lista(7,45,32,134,563,23)
llamada_2 = crear_lista(65,67)
llamada_3 = crear_lista(6)

# Imprimimos la lista.
print(llamada_1)
print(llamada_2)
print(llamada_3)

· · · Resto código · · ·

# Llamamos a la función.
llamada_1 = crear_lista(7,45,32,134,563,23)
llamada_2 = crear_lista(65,67)
llamada_3 = crear_lista(6)

# Imprimimos la lista.
print(llamada_1)
print(llamada_2)
print(llamada_3)

[7, 45, 32, 134, 563, 23]
[65, 67]
[6]

# Añadimos los datos a la lista.
    for dato in args:
        lista.append(dato)

# Añadimos los datos a la lista.
    for dato in args:
        lista.append(dato)

def funcion(*args):
    # Imprimimos la tupla generada
    print(args)
    # Comprobamos el tipo de dato que es
    print(type(args))

funcion(10,20)

def funcion(*args):
    # Imprimimos la tupla generada
    print(args)
    # Comprobamos el tipo de dato que es
    print(type(args))

funcion(10,20)

(10, 20)
<class 'tuple'>

def funcion(mi_args):
    # Imprimimos la tupla generada
    print(mi_args)
    # Comprobamos el tipo de dato que es
    print(type(mi_args))

tupla = (10,20)

funcion(tupla)

def funcion(mi_args):
    # Imprimimos la tupla generada
    print(mi_args)
    # Comprobamos el tipo de dato que es
    print(type(mi_args))

tupla = (10,20)

funcion(tupla)

(10, 20)
<class 'tuple'>

def funcion(*objetos):
    # Imprimimos la tupla generada
    print(*objetos)

funcion("hola", 34.6, 19, True)

def funcion(*objetos):
    # Imprimimos la tupla generada
    print(*objetos)

funcion("hola", 34.6, 19, True)

hola 34.6 19 True

print()

def print(*values: object, sep:" ", end:"\n")

def print(*values: object, sep:" ", end:"\n")

print()

print("hola", 34.6, 19, True)

print("hola", 34.6, 19, True)

hola 34.6 19 True

def funcion(a, b, *args):
    print(a, b, args)

funcion(1, 4, 5, 23, 45)

def funcion(a, b, *args):
    print(a, b, args)

funcion(1, 4, 5, 23, 45)

1 4 (5, 23, 45)

def funcion(a, b, *args, c):
    print(a, b, args, c)

funcion(1, 4, 5, 23, 45, 50)

def funcion(a, b, *args, c):
    print(a, b, args, c)

funcion(1, 4, 5, 23, 45, 50)

TypeError: funcion() missing 1 required keyword-only argument: 'c'

def funcion(a, b, *args, c=10):
    print(a, b, args, c)

funcion(1, 4, 5, 23, 45)

def funcion(a, b, *args, c=10):
    print(a, b, args, c)

funcion(1, 4, 5, 23, 45)

1 4 (5, 23, 45) 10

def funcion(a, b, *args, c=10):
    print(a, b, args, c)

funcion(1,4,5,23,45,c=1500)

def funcion(a, b, *args, c=10):
    print(a, b, args, c)

funcion(1,4,5,23,45,c=1500)

1 4 (5, 23, 45) 1500

def suma(a):
    print(f"El resultado es: {a}.")

suma(10+20)

def suma(a):
    print(f"El resultado es: {a}.")

suma(10+20)

El resultado es: 30.

suma(30)

suma(30)

def resolver_expresion(a):
    print(f"El resultado de la expresión es: {a}.")

resolver_expresion(a = 10 == 10)

def resolver_expresion(a):
    print(f"El resultado de la expresión es: {a}.")

resolver_expresion(a = 10 == 10)

El resultado de la expresión es: True.

resolver_expresion(a = True)

resolver_expresion(a = True)

def diccionario(**kwargs):
    print(kwargs)

diccionario(nombre="Gabriela", 
            apellidos="Gómez de la barca", 
            edad="27")

def diccionario(**kwargs):
    print(kwargs)

diccionario(nombre="Gabriela", 
            apellidos="Gómez de la barca", 
            edad="27")

{'nombre': 'Gabriela', 'apellidos': 'Gómez de la barca', 'edad': '27'}

def diccionario(**pares):
    print(pares)

diccionario(nombre="Gabriela", 
            apellidos="Gómez de la barca", 
            edad="27")

def diccionario(**pares):
    print(pares)

diccionario(nombre="Gabriela", 
            apellidos="Gómez de la barca", 
            edad="27")

def datos(*args, **kwargs):
    print(args)
    print(kwargs)
    
usuario1 = {"nombre":"Gabriela", 
            "apellidos":"Gómez de la barca", 
            "edad":"27"}
    
datos(10,50,60, **usuario1)

def datos(*args, **kwargs):
    print(args)
    print(kwargs)
    
usuario1 = {"nombre":"Gabriela", 
            "apellidos":"Gómez de la barca", 
            "edad":"27"}
    
datos(10,50,60, **usuario1)

(10, 50, 60)
{'nombre': 'Gabriela', 'apellidos': 'Gómez de la barca', 'edad': '27'}

def datos(**kwargs, *args):

def datos(**kwargs, *args):

SyntaxError: arguments cannot follow var-keyword argument

conexion = {
    "host": "localhost",
    "user": "root",
    "password": "1234",
    "database": "bd",
}

conexion = {
    "host": "localhost",
    "user": "root",
    "password": "1234",
    "database": "bd",
}

argumentos = {"Nombre": "Enrique", 
              "Edad": 32, 
              "Telefono": "123456789"}

print(type(argumentos.items()))
print(argumentos.items())

argumentos = {"Nombre": "Enrique", 
              "Edad": 32, 
              "Telefono": "123456789"}

print(type(argumentos.items()))
print(argumentos.items())

<class 'dict_items'>
dict_items([('Nombre', 'Enrique'), ('Edad', 32), ('Telefono', '123456789')])

def info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"Clave: {clave}, Valor: {valor}")

argumentos = {"Nombre": "Enrique", 
              "Edad": 32, 
              "Teléfono": "123456789"}

info(**argumentos)

def info(**kwargs):
    for clave, valor in kwargs.items():
        print(f"Clave: {clave}, Valor: {valor}")

argumentos = {"Nombre": "Enrique", 
              "Edad": 32, 
              "Teléfono": "123456789"}

info(**argumentos)

Clave: Nombre, Valor: Enrique
Clave: Edad, Valor: 32
Clave: Teléfono, Valor: 123456789

lambda parámetros : expresión

lambda parámetros : expresión

lambda x, y: x + y

lambda x, y: x + y

def sumar(x, y):
    return x + y

def sumar(x, y):
    return x + y

suma = lambda x, y: x + y

print(suma(5, 20))
print(suma(3, 7))

suma = lambda x, y: x + y

print(suma(5, 20))
print(suma(3, 7))

25
10

suma = lambda x, y: x + y

operacion_1 = suma(5, 20)
operacion_2 = suma(3, 7)

print(operacion_1)
print(operacion_2)

suma = lambda x, y: x + y

operacion_1 = suma(5, 20)
operacion_2 = suma(3, 7)

print(operacion_1)
print(operacion_2)

25
10

# Calcula raíces cuadradas y las devuelve en una lista
def raices_cuadradas(numeros):
    def raiz_cuadrada(numero):
        return numero ** 2
    
    raices = map(raiz_cuadrada, numeros)
    return list(raices)

# Lista para probar la función
lista_numeros = [9, 15, 150, 63, 70]

# Se almacena la lista devuelta por la función
resultado = raices_cuadradas(lista_numeros)

# Comprobamos los valores
print(resultado)

# Calcula raíces cuadradas y las devuelve en una lista
def raices_cuadradas(numeros):
    def raiz_cuadrada(numero):
        return numero ** 2
    
    raices = map(raiz_cuadrada, numeros)
    return list(raices)

# Lista para probar la función
lista_numeros = [9, 15, 150, 63, 70]

# Se almacena la lista devuelta por la función
resultado = raices_cuadradas(lista_numeros)

# Comprobamos los valores
print(resultado)

[81, 225, 22500, 3969, 4900]

numero ** 2

numero ** 2

map(funcion, objeto iterable)

map(funcion, objeto iterable)

raices = map(raiz_cuadrada, numeros)

raices = map(raiz_cuadrada, numeros)

resultado = raices_cuadradas(lista_numeros)

resultado = raices_cuadradas(lista_numeros)

return list(raices)

return list(raices)

resultado = raices_cuadradas(lista_numeros)

resultado = raices_cuadradas(lista_numeros)

# Calcula la raíz cuadrada
def raiz_cuadrada(numero):
    return numero ** 2

# Lista con números
lista_numeros = [9, 15, 150, 63, 70]

# Hacemos los cálculos
resultado = map(raiz_cuadrada, lista_numeros)

# Comprobamos el tipo de dato que crea map
print(type(resultado))

# Creamos la lista con los cálculos
lista_raices = list(resultado)

# Comprobamos el resultado
print(lista_raices)

# Calcula la raíz cuadrada
def raiz_cuadrada(numero):
    return numero ** 2

# Lista con números
lista_numeros = [9, 15, 150, 63, 70]

# Hacemos los cálculos
resultado = map(raiz_cuadrada, lista_numeros)

# Comprobamos el tipo de dato que crea map
print(type(resultado))

# Creamos la lista con los cálculos
lista_raices = list(resultado)

# Comprobamos el resultado
print(lista_raices)

<class 'map'>
[81, 225, 22500, 3969, 4900]

# Calcula la raíz cuadrada
def raiz_cuadrada(numero):
    return numero ** 2

# Calcula la raíz cuadrada
def raiz_cuadrada(numero):
    return numero ** 2

# Hacemos los cálculos
resultado = map(raiz_cuadrada, lista_numeros)

# Hacemos los cálculos
resultado = map(raiz_cuadrada, lista_numeros)

# Comprobamos el tipo de dato que crea map
print(type(resultado))

# Comprobamos el tipo de dato que crea map
print(type(resultado))

<class 'map'>

# Creamos la lista con los cálculos
lista_raices = list(resultado)

# Creamos la lista con los cálculos
lista_raices = list(resultado)

# Procesa listas de números y devuelve la raíz cuadrada
def raices_cuadradas(numeros):
    cuadrados = map(lambda numero: numero ** 2, numeros)
    return list(cuadrados)

# Lista para probar la función
lista_numeros = [9, 15, 150, 63, 70]

# Se crea la lista con las raices cuadradas calculadas
raices = raices_cuadradas(lista_numeros)

# Comprobamos los valores
print(raices)

# Procesa listas de números y devuelve la raíz cuadrada
def raices_cuadradas(numeros):
    cuadrados = map(lambda numero: numero ** 2, numeros)
    return list(cuadrados)

# Lista para probar la función
lista_numeros = [9, 15, 150, 63, 70]

# Se crea la lista con las raices cuadradas calculadas
raices = raices_cuadradas(lista_numeros)

# Comprobamos los valores
print(raices)

[81, 225, 22500, 3969, 4900]

raices = raices_cuadradas(lista_numeros)

raices = raices_cuadradas(lista_numeros)

cuadrados = map(lambda numero: numero ** 2, numeros)

cuadrados = map(lambda numero: numero ** 2, numeros)

cuadrados = map(lambda numero: numero ** 2, numeros)

. . .

lista_numeros = [9, 15, 150, 63, 70]

raices = raices_cuadradas(lista_numeros)

cuadrados = map(lambda numero: numero ** 2, numeros)

. . .

lista_numeros = [9, 15, 150, 63, 70]

raices = raices_cuadradas(lista_numeros)

def funcion():
    pass

print(type(funcion))

def funcion():
    pass

print(type(funcion))

<class 'function'>

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(a)

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(a)

Función B ejecutada
Función A ejecutada

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(10)

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(10)

TypeError: 'int' object is not callable

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(a)

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Función B ejecutada")
    funcion() # Llama a la función que se pasa como argumento

# Llamada a la función b pasando la función a como argumento
b(a)

Función B ejecutada
Función A ejecutada

print()

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Se ha iniciado la función")
    funcion() # Llama a la función que se pasa como argumento
    print("Función B ejecutada")

# Llamada a la función b pasando la función a como argumento
b(a)

def a():
    print("Función A ejecutada")

def b(funcion):
    print("Se ha iniciado la función")
    funcion() # Llama a la función que se pasa como argumento
    print("Función B ejecutada")

# Llamada a la función b pasando la función a como argumento
b(a)

Se ha iniciado la función
Función A ejecutada
Función B ejecutada

print("Se ha iniciado la función")

print("Función B ejecutada")

def sumar():
    print(10 + 10)

def restar():
    print(10 - 20)

def multiplicar():
    print(45 * 2)

def dividir():
    print(4 / 87)

def sumar():
    print(10 + 10)

def restar():
    print(10 - 20)

def multiplicar():
    print(45 * 2)

def dividir():
    print(4 / 87)

def sumar():
    print("El resultado de la operación es: ")
    print(10 + 10)
    print("Operación realizada con éxito.")

def restar():
    print("El resultado de la operación es: ")
    print(10 - 20)
    print("Operación realizada con éxito.")

def multiplicar():
    print("El resultado de la operación es: ")
    print(45 * 2)
    print("Operación realizada con éxito.")

def dividir():
    print("El resultado de la operación es: ")
    print(4 / 87)
    print("Operación realizada con éxito.")

def sumar():
    print("El resultado de la operación es: ")
    print(10 + 10)
    print("Operación realizada con éxito.")

def restar():
    print("El resultado de la operación es: ")
    print(10 - 20)
    print("Operación realizada con éxito.")

def multiplicar():
    print("El resultado de la operación es: ")
    print(45 * 2)
    print("Operación realizada con éxito.")

def dividir():
    print("El resultado de la operación es: ")
    print(4 / 87)
    print("Operación realizada con éxito.")

print()

def decoradora(funcion_parametro):
    print("El resultado de la operación es: ")
    funcion_parametro()
    print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

def decoradora(funcion_parametro):
    print("El resultado de la operación es: ")
    funcion_parametro()
    print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

El resultado de la operación es: 
20
Operación realizada con éxito.

print()

print()

def decoradora(funcion_parametro):
    print("El resultado de la operación es: ")
    funcion_parametro()
    print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

@decoradora
def restar():
    print(10 - 20)

@decoradora
def multiplicar():
    print(45 * 2)
    
@decoradora
def dividir():
    print(4 / 87)

def decoradora(funcion_parametro):
    print("El resultado de la operación es: ")
    funcion_parametro()
    print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

@decoradora
def restar():
    print(10 - 20)

@decoradora
def multiplicar():
    print(45 * 2)
    
@decoradora
def dividir():
    print(4 / 87)

El resultado de la operación es: 
20
Operación realizada con éxito.
El resultado de la operación es:
-10
Operación realizada con éxito.
El resultado de la operación es:
90
Operación realizada con éxito.
El resultado de la operación es:
0.04597701149425287
Operación realizada con éxito.

print()

def decoradora(funcion_parametro):
    def interna():
        #código de la función interna
    return interna

def decoradora(funcion_parametro):
    def interna():
        #código de la función interna
    return interna

def a(b) -> c

def a(b) -> c

def decoradora(funcion_parametro):
    def interna():
        print("El resultado de la operación es: ")
        funcion_parametro()
        print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

def decoradora(funcion_parametro):
    def interna():
        print("El resultado de la operación es: ")
        funcion_parametro()
        print("Operación realizada con éxito.")

@decoradora
def sumar():
    print(10 + 10)

sumar()

sumar()

TypeError: 'NoneType' object is not callable

def decoradora(funcion_parametro):
    def interna():
        print("El resultado de la operación es: ")
        funcion_parametro()
        print("Operación realizada con éxito.")
    return interna

@decoradora
def sumar():
    print(10 + 10)

sumar()

def decoradora(funcion_parametro):
    def interna():
        print("El resultado de la operación es: ")
        funcion_parametro()
        print("Operación realizada con éxito.")
    return interna

@decoradora
def sumar():
    print(10 + 10)

sumar()

El resultado de la operación es: 
20
Operación realizada con éxito.

def sumar(num1, num2):
    print(num1 + num2)

def sumar(num1, num2):
    print(num1 + num2)

sumar(40,54)
sumar(100,305)
sumar(48,52)

sumar(40,54)
sumar(100,305)
sumar(48,52)

94
405
100

def a(b):
    def c():
        print("El resultado de la operación es: ")
        b()
        print("Operación realizada con éxito.")
    return c

@a
def sumar(num1, num2):
    print(num1 + num2)
    
sumar(40,54)
sumar(100,305)
sumar(48,52)

def a(b):
    def c():
        print("El resultado de la operación es: ")
        b()
        print("Operación realizada con éxito.")
    return c

@a
def sumar(num1, num2):
    print(num1 + num2)
    
sumar(40,54)
sumar(100,305)
sumar(48,52)

TypeError: a.<locals>.c() takes 0 positional arguments but 2 were given

def a(b):
    def c(num1,num2):
        print(f"El resultado de la operación es: ")
        b()
        print("Operación realizada con éxito.")
    return c

@a
def sumar(num1, num2):
    print(num1 + num2)

sumar(40,54)
sumar(100,305)
sumar(48,52)

def a(b):
    def c(num1,num2):
        print(f"El resultado de la operación es: ")
        b()
        print("Operación realizada con éxito.")
    return c

@a
def sumar(num1, num2):
    print(num1 + num2)

sumar(40,54)
sumar(100,305)
sumar(48,52)

TypeError: sumar() missing 2 required positional arguments: 'num1' and 'num2'

def a(b):
    def c(num1,num2):
        print(f"El resultado de la operación es: ")
        b(num1, num2)
        print("Operación realizada con éxito.")
    return c
@a
def sumar(num1, num2):
    print(num1 + num2)
    
sumar(40,54)

def a(b):
    def c(num1,num2):
        print(f"El resultado de la operación es: ")
        b(num1, num2)
        print("Operación realizada con éxito.")
    return c
@a
def sumar(num1, num2):
    print(num1 + num2)
    
sumar(40,54)

El resultado de la operación es: 
94
Operación realizada con éxito.

def a(b):
    def c(*args):
        print(f"El resultado de la operación es: ")
        b(*args)
        print("Operación realizada con éxito.")
    return c


@a
def sumar(num1, num2):
    print(num1 + num2)
    
@a
def restar(num1, num2, num3, num4):
    print(num1 - num2 - num3 - num4)
    
sumar(30,50)
restar(40,54,60,43)

def a(b):
    def c(*args):
        print(f"El resultado de la operación es: ")
        b(*args)
        print("Operación realizada con éxito.")
    return c


@a
def sumar(num1, num2):
    print(num1 + num2)
    
@a
def restar(num1, num2, num3, num4):
    print(num1 - num2 - num3 - num4)
    
sumar(30,50)
restar(40,54,60,43)

El resultado de la operación es: 
80
Operación realizada con éxito.
El resultado de la operación es:
-117
Operación realizada con éxito.

import math

def a(b):
    def c(*args):
        print("Empieza el cálculo...")
        b(*args)
        print("Operación realizada con éxito.")
    return c

@a
def area_rectangulo(base, altura): 
    print(f"El área del rectángulo es: {base * altura}.")


@a
def area_triangulo(base, altura):
    print(f"El área del rectángulo es: {base * altura / 2}")


@a
def area_circulo(radio):
    print(f"El área del círculo es {math.pi * radio ** 2}")

import math

def a(b):
    def c(*args):
        print("Empieza el cálculo...")
        b(*args)
        print("Operación realizada con éxito.")
    return c

@a
def area_rectangulo(base, altura): 
    print(f"El área del rectángulo es: {base * altura}.")


@a
def area_triangulo(base, altura):
    print(f"El área del rectángulo es: {base * altura / 2}")


@a
def area_circulo(radio):
    print(f"El área del círculo es {math.pi * radio ** 2}")

area_rectangulo(10,40)

area_rectangulo(10,40)

Empieza el cálculo...
El área del rectángulo es: 400.
Operación realizada con éxito.

area_rectangulo(altura=40,base=10)

area_rectangulo(altura=40,base=10)

TypeError: a.<locals>.c() got an unexpected keyword argument 'altura'

import math

def a(b):
    def c(*args, **kwargs):
        print("Empieza el cálculo...")
        b(*args, **kwargs)
        print("Operación realizada con éxito.\n")
    return c

@a
def area_rectangulo(base, altura): 
    print(f"El área del rectángulo es: {base * altura}.")

@a
def area_triangulo(base, altura):
    print(f"El área del rectángulo es: {base * altura / 2}")

@a
def area_circulo(radio):
    print(f"El área del círculo es {math.pi * radio ** 2}")
    
area_rectangulo(altura=40,base=10)
area_rectangulo(base=6,altura=10)
area_circulo(radio=2)

import math

def a(b):
    def c(*args, **kwargs):
        print("Empieza el cálculo...")
        b(*args, **kwargs)
        print("Operación realizada con éxito.\n")
    return c

@a
def area_rectangulo(base, altura): 
    print(f"El área del rectángulo es: {base * altura}.")

@a
def area_triangulo(base, altura):
    print(f"El área del rectángulo es: {base * altura / 2}")

@a
def area_circulo(radio):
    print(f"El área del círculo es {math.pi * radio ** 2}")
    
area_rectangulo(altura=40,base=10)
area_rectangulo(base=6,altura=10)
area_circulo(radio=2)

Empieza el cálculo...
El área del rectángulo es: 400.
Operación realizada con éxito.

Empieza el cálculo...
El área del rectángulo es: 60.
Operación realizada con éxito.

Empieza el cálculo...
El área del círculo es 12.566370614359172
Operación realizada con éxito.

print()

def generadora():
    for i in range(0, 100):
        return i

def generadora():
    for i in range(0, 100):
        return i

def generadora():
    for i in range(0, 100):
        return i

print(generadora())

def generadora():
    for i in range(0, 100):
        return i

print(generadora())

0

print()

def generadora():
    for i in range(0, 100):
        print(i)

generadora()

def generadora():
    for i in range(0, 100):
        print(i)

generadora()

0
1
2
. . . 
99

def generadora_numeros():
    lista_valores = []
    for i in range(0, 100):
        lista_valores.append(i)
    return lista_valores

valores = generadora_numeros()
print(valores)

def generadora_numeros():
    lista_valores = []
    for i in range(0, 100):
        lista_valores.append(i)
    return lista_valores

valores = generadora_numeros()
print(valores)

[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]

def generadora():
    for i in range(0, 100):
        yield i

print(generadora())

def generadora():
    for i in range(0, 100):
        yield i

print(generadora())

<generator object generadora at 0x00000225107FC520>

print()

def generadora():
    for i in range(0, 100):
        yield i

rango = generadora()

def generadora():
    for i in range(0, 100):
        yield i

rango = generadora()

print(next(rango))
print(next(rango))
print(next(rango))

print(next(rango))
print(next(rango))
print(next(rango))

0
1
2

def generadora():
    for i in range(0, 100):
        yield i

rango = generadora()

print(next(rango))

print("Acciones independientes a la función.")

print(next(rango))
print(next(rango))

def generadora():
    for i in range(0, 100):
        yield i

rango = generadora()

print(next(rango))

print("Acciones independientes a la función.")

print(next(rango))
print(next(rango))

0
Acciones independientes a la función.
1
2

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"


rango = generadora()

print(next(rango))
print(next(rango))
print(next(rango))
print(next(rango))

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"


rango = generadora()

print(next(rango))
print(next(rango))
print(next(rango))
print(next(rango))

0 - par
1 - impar
2 - par
3 - impar

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            return f"{i} - par"
        else:
            return f"{i} - impar"


rango = generadora()

print(rango)
print(rango)
print(rango)
print(rango)

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            return f"{i} - par"
        else:
            return f"{i} - impar"


rango = generadora()

print(rango)
print(rango)
print(rango)
print(rango)

0 - par
0 - par
0 - par
0 - par

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            return f"{i} - par"
        else:
            return f"{i} - impar"

rango = generadora()

print(type(rango))
print(next(rango))

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            return f"{i} - par"
        else:
            return f"{i} - impar"

rango = generadora()

print(type(rango))
print(next(rango))

<class 'str'>

rango = generadora()
print(type(rango))

rango = generadora()
print(type(rango))

<class 'generator'>

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"

rango = generadora()

# Se crea la lista a partir del objeto generator
lista_generador = list(rango)

print(lista_generador)

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"

rango = generadora()

# Se crea la lista a partir del objeto generator
lista_generador = list(rango)

print(lista_generador)

['0 - par', '1 - impar', '2 - par', '3 - impar', '4 - par', '5 - impar', '6 - par', '7 - impar', '8 - par', '9 - impar']

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"

rango = generadora()
lista_generador = list(rango)

print(lista_generador[7])
print(lista_generador[2])

def generadora():
    for i in range(0, 10):
        if i % 2 == 0:
            yield f"{i} - par"
        else:
            yield f"{i} - impar"

rango = generadora()
lista_generador = list(rango)

print(lista_generador[7])
print(lista_generador[2])

7 - impar
2 - par

def generadora():
    for i in range(0, 3):
        if i % 2 == 0:
            yield i

rango = generadora()

print(next(rango))
print(next(rango))

print(next(rango))

def generadora():
    for i in range(0, 3):
        if i % 2 == 0:
            yield i

rango = generadora()

print(next(rango))
print(next(rango))

print(next(rango))

0
2

def generadora():
    for i in range(0, 3):
        if i % 2 == 0:
            yield i

rango = generadora()

try: 
    print(next(rango))
    print(next(rango))
    print(next(rango))
except StopIteration:
    print("La ejecución finalizó.")

def generadora():
    for i in range(0, 3):
        if i % 2 == 0:
            yield i

rango = generadora()

try: 
    print(next(rango))
    print(next(rango))
    print(next(rango))
except StopIteration:
    print("La ejecución finalizó.")

0
2
La ejecución finalizó.

print()