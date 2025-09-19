# Multiplica con dos números
def multiplicar(a, b):
    return a * b

# Multiplica con dos números
def multiplicar(a, b):
    return a * b

# Esta función devuelve un resultado aleatorio

# Esta función devuelve un resultado aleatorio

# Paso 1: Solicitar al usuario un número
# Paso 2: Convertir el número a un número entero
# Paso 3: Comprobar si el número es par o impar

# Paso 1: Solicitar al usuario un número
# Paso 2: Convertir el número a un número entero
# Paso 3: Comprobar si el número es par o impar

# BUG: Este bucle genera mal los resultados cuando se usan valores negativos.
for i in range(maximo):

# BUG: Este bucle genera mal los resultados cuando se usan valores negativos.
for i in range(maximo):

# FIXME: La función es ineficiente, probar con una generadora
def procesar_valores(valores):

# FIXME: La función es ineficiente, probar con una generadora
def procesar_valores(valores):

# TODO: Implementar la función 'calcular_impuestos()'

# TODO: Implementar la función 'calcular_impuestos()'

# NOTE: Mejora el rendimiento general. Manipular con cautela.
def procesador():

# NOTE: Mejora el rendimiento general. Manipular con cautela.
def procesador():

# BUG(Ana): La función produce un fallo aleatorio.

# BUG(Ana): La función produce un fallo aleatorio.

# Acepta un str y devuelve un int
def longitud(cadena):
    return len(cadena)

# Acepta un str y devuelve un int
def longitud(cadena):
    return len(cadena)

def longitud(cadena: str) -> int:
    return len(cadena)

def longitud(cadena: str) -> int:
    return len(cadena)

def longitud(cadena: str) -> int:
    return len(cadena)
print(type(longitud("Hola")))

def longitud(cadena: str) -> int:
    return len(cadena)
print(type(longitud("Hola")))

<class 'int'>

def longitud(valor: object) -> float:
    pass

def longitud(valor: object) -> float:
    pass

def longitud(valor: object) -> object:
    pass

def longitud(valor: object) -> object:
    pass

def longitud(par1: object, par2: int, par3: float) -> float:
    pass

def longitud(par1: object, par2: int, par3: float) -> float:
    pass

print()

def print(
    *values: object,
    sep: str | None = " ",
    end: str | None = "\n",
    file: SupportsWrite[str] | None = None,
    flush: Literal[False] = False,
) -> None:

def print(
    *values: object,
    sep: str | None = " ",
    end: str | None = "\n",
    file: SupportsWrite[str] | None = None,
    flush: Literal[False] = False,
) -> None:

print()

print()

print()

print(print())

print(print())

None

print()

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
suma_decimales(10.5, 20.4)

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
suma_decimales(10.5, 20.4)

30.9

print()

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
print(suma_decimales(10.5, 20.4))

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
print(suma_decimales(10.5, 20.4))

30.9
None

print()

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
suma = suma_decimales(10.5, 20.4)
print(type(suma))

def suma_decimales(a: float, b: float) -> None:
    print(a + b)
suma = suma_decimales(10.5, 20.4)
print(type(suma))

30.9
<class 'NoneType'>

print()

def suma_decimales(a: float, b: float) -> float:
    return a + b
suma = suma_decimales(10.5, 20.4)
print(type(suma))

def suma_decimales(a: float, b: float) -> float:
    return a + b
suma = suma_decimales(10.5, 20.4)
print(type(suma))

<class 'float'>

"""
Comentario
de varias
líneas.
"""

"""
Comentario
de varias
líneas.
"""

"""Una línea"""

"""Una línea"""

python

E:\Cursos\Python>python          
Python 3.12.1 (tags/v3.12.1:2305ca5, Dec  7 2023, 22:03:25) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>>

>>> help(int) 
Help on class int in module builtins:

class int(object)
 |  int([x]) -> integer
 |  int(x, base=10) -> integer

. . . Resto de las explicaciones . . .

print(int.__doc__)

print(int.__doc__)

def par_impar(numero):
    """
    Solicita un número al usuario con input().
    Lo transforma a tipo int.
    Indica en la consola si el número es par o impar.
    """
    numero = int(numero)
    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")

par_impar(7)

def par_impar(numero):
    """
    Solicita un número al usuario con input().
    Lo transforma a tipo int.
    Indica en la consola si el número es par o impar.
    """
    numero = int(numero)
    if numero % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")

par_impar(7)

El número es impar.

print(par_impar.__doc__)

print(par_impar.__doc__)

Solicita un número al usuario coninput().
Lo transforma a tipoint.
Indica en la consola si el número es par o impar.

help(par_impar)

help(par_impar)

help on function par_impar in module __main__:

par_impar(numero)
    Solicita un número al usuario con input().
    Lo transforma a tipo int.
    Indica en la consola si el número es par o impar.

""" docstring del módulo """

class Clase:
    """ docstring de la clase """
    def metodo(self):
        """ docstring del método """

def funcion():
    """ docstring de la función """

""" docstring del módulo """

class Clase:
    """ docstring de la clase """
    def metodo(self):
        """ docstring del método """

def funcion():
    """ docstring de la función """

print("hola")

    """Docstring mal indentada"""

print("hola")

    """Docstring mal indentada"""

IndentationError: unexpected indent