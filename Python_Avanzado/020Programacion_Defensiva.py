if (a > b) {
    
}

if (a > b) {
    
}

SyntaxError: invalid syntax
Error de sintaxis: sintaxis inválida

print(variable)

print(variable)

NameError: name 'variable' is not defined. Did you mean: 'callable'?
Error de nombre: el nombre 'variable' no está definido. ¿Quisiste decir 'callable'?

numero = 0

while numero < 4: 
    print(numero)

numero = 0

while numero < 4: 
    print(numero)

0 
. . .
(ejecuta este valor infinitamente)

numero = 0

while numero < 4:
    numero += 1
    print(numero)

numero = 0

while numero < 4:
    numero += 1
    print(numero)

1
2
3
4

def sumar(a, b):
    return a + b

print(sumar("¡hola", "mundo!"))

def sumar(a, b):
    return a + b

print(sumar("¡hola", "mundo!"))

¡holamundo!

def sumar(a, b):
    return a + b

print(sumar(10, 70))

def sumar(a, b):
    return a + b

print(sumar(10, 70))

80

def dividir(a, b):
    return a / b

dividendo = int(input("Dividendo: "))
divisor = int(input("Divisor: "))

operacion = dividir(dividendo, divisor)

print(operacion)

def dividir(a, b):
    return a / b

dividendo = int(input("Dividendo: "))
divisor = int(input("Divisor: "))

operacion = dividir(dividendo, divisor)

print(operacion)

Dividendo: 10
Divisor: 3
3.3333333333333335

def dividir(a, b):
    return a / b

... 
Resto del código

def dividir(a, b):
    return a / b

... 
Resto del código

Dividendo: 10
Divisor: 0

console.log(10 / 0); 
console.log(-10 / 0);

Infinity
-Infinity

import

a = 10
b = 20

print("----LOCALES----")
print(locals())

print("----GLOBALES----")
print(globals())

a = 10
b = 20

print("----LOCALES----")
print(locals())

print("----GLOBALES----")
print(globals())

----LOCALES----
{Otras palabras..., 'a': 10, 'b': 20}
----GLOBALES----
{Otras palabras..., 'a': 10, 'b': 20}

a = 45
a += 10

a = 45
a += 10

def suma(num1,num2):
    return num1 + num2

operacion_1 = suma(10,30)
operacion_2 = suma(7,3)

print(operacion_1)
print(operacion_2)

def suma(num1,num2):
    return num1 + num2

operacion_1 = suma(10,30)
operacion_2 = suma(7,3)

print(operacion_1)
print(operacion_2)

40
10

print()

[Running] python -u "e:\Cursos\Python\tempCodeRunnerFile.py"
40
[Done] exited with code=0 in 0.169 seconds

print(operacion_2)

def (a, b):
    pass

def (a, b):
    pass

SyntaxError: invalid syntax
Error de sintaxis: sintaxis inválida

numero_1 = int(input("Número 1: "))
numero_2 = int(input("Número 2: "))

suma = numero_1 + numero_2

print(f"Resultado: {suma}.")

numero_1 = int(input("Número 1: "))
numero_2 = int(input("Número 2: "))

suma = numero_1 + numero_2

print(f"Resultado: {suma}.")

Número 1: 40
Número 2: 34
Resultado: 74.

ValueError: invalid literal for int() with base 10: 'Q'
Error de valor: literal inválido para int() con base 10: 'Q'

def (a, b):
    pass

def (a, b):
    pass

def nombre_funcion(parametros):
    # Bloque de código de la función

def nombre_funcion(parametros):
    # Bloque de código de la función

def (a, b):

def nombre_funcion(a, b):

print(a)

print(a)

NameError: name 'a' is not defined
Error de nombre: el nombre 'a' no está definido

def funcion():
    a = 10

print(a)

def funcion():
    a = 10

print(a)

sum("¡Hola!")

sum("¡Hola!")

TypeError: unsupported operand type(s) for +: 'int' and 'str'
Error de tipo: tipo(s) de operandos no soportados para +: 'int' y 'str'

a = 10 + "10"

a = 10 + "10"

numeros = [87, 10, 7]

print(numeros[5])

numeros = [87, 10, 7]

print(numeros[5])

IndexError: list index out of range
Error de índice: índice de lista fuera de rango

diccionario = {}

print(diccionario["clave_cualquiera"])

diccionario = {}

print(diccionario["clave_cualquiera"])

KeyError: 'clave_cualquiera'
Error de clave: 'clave_cualquiera'

lista = []

lista.inventado()

lista = []

lista.inventado()

AttributeError: 'list' object has no attribute 'inventado'
Error de atributo: el objeto 'list' no tiene el atributo 'inventado'

import pygame

import pygame

ModuleNotFoundError: No module named 'pygame'
Error de módulo no encontrado: no hay un módulo llamado 'pygame'

archivo = open("ruta_inexistente/archivo.txt", "r")

archivo = open("ruta_inexistente/archivo.txt", "r")

FileNotFoundError: [Errno 2] No such file or directory: 'ruta_inexistente/archivo.txt'
Error por archivo no encontrado: [Error n.º 2] No existe tal archivo o directorio

3/0

3/0

ZeroDivisionError: division by zero
Error por división por cero: división por cero

with open("archivo*cualquiera", "r") as archivo:
    pass

with open("archivo*cualquiera", "r") as archivo:
    pass

OSError: [Errno 22] Invalid argument: 'archivo*cualquiera'
Error de sistema operativo: [Error n.º 22] Argumento inválido: 'archivo*cualquiera'

variable = True

if variable:
print("El valor es True")

variable = True

if variable:
print("El valor es True")

IndentationError: expected an indented block after 'if' statement
Error de indentación: se esperaba un bloque indentado después de la declaración 'if'

try:
    # Código indentado

try:
    # Código indentado

try:
    pass

try:
    pass

SyntaxError: expected 'except' or 'finally' block
Error de sintaxis: se esperaba un bloque 'except' o 'finally'

try:
    # Código indentado
except tipo_de_excepcion (opcional):
    # Código indentado

try:
    # Código indentado
except tipo_de_excepcion (opcional):
    # Código indentado

try:
    # Código indentado
except tipo_de_excepcion (opcional):
    # Código indentado
finally:
    # Código indentado

try:
    # Código indentado
except tipo_de_excepcion (opcional):
    # Código indentado
finally:
    # Código indentado

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    except ZeroDivisionError:
        # Si hay excepción se ejecuta esto:
        print("No se puede dividir por cero.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación ha finalizado.")
        
dividir(10,3)

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    except ZeroDivisionError:
        # Si hay excepción se ejecuta esto:
        print("No se puede dividir por cero.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación ha finalizado.")
        
dividir(10,3)

No se puede dividir por cero.
La operación de división ha finalizado.

dividir(10,0)

dividir(10,0)

dividir(10,"Texto")

dividir(10,"Texto")

TypeError: unsupported operand type(s) for /: 'int' and 'str'
Error de tipo: tipos de operando no compatibles para el operador de división '/': 'int' y 'str'

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    except:
        # Se maneja la excepción
        print("Ocurrió un error.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación de división ha finalizado.")
        
dividir(10,"texto")

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    except:
        # Se maneja la excepción
        print("Ocurrió un error.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación de división ha finalizado.")
        
dividir(10,"texto")

Ocurrió un error.
La operación de división ha finalizado.

dividir(10,0)

dividir(10,0)

Ocurrió un error.
La operación de división ha finalizado.

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    # Manejamos dos posibles excepciones
    except ZeroDivisionError:
        print("No se puede dividir por cero.")
    except TypeError:
        print("Valor incorrecto. Pon un número.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación ha finalizado.")

def dividir(dividendo, divisor):
    try:
        # Intentamos realizar la división
        resultado = round(dividendo / divisor, 2)
        print(resultado)
    # Manejamos dos posibles excepciones
    except ZeroDivisionError:
        print("No se puede dividir por cero.")
    except TypeError:
        print("Valor incorrecto. Pon un número.")
    finally:
        # Mostramos un mensaje de finalización
        print("La operación ha finalizado.")

dividir(10,"texto")

dividir(10,"texto")

Valor incorrecto. Pon un número.
La operación ha finalizado.

dividir(10,0)

dividir(10,0)

No se puede dividir por cero.
La operación ha finalizado.

while True:
    try:
        # Código a validar
        break # finaliza la validación
    except [tipo de excepción]:        
        # Código si falla la validación

while True:
    try:
        # Código a validar
        break # finaliza la validación
    except [tipo de excepción]:        
        # Código si falla la validación

# Estado de bandera False por defecto
bandera = False

while not bandera:
    # Dato a validar 
    if [expresión de validación]:
        bandera = True # Se valida el estado
    else:
        # Código si falla la validación

# Estado de bandera False por defecto
bandera = False

while not bandera:
    # Dato a validar 
    if [expresión de validación]:
        bandera = True # Se valida el estado
    else:
        # Código si falla la validación

edad = int(input("Introduce tu edad: "))

edad = int(input("Introduce tu edad: "))

Introduce tu edad: 32.1
------------------------
Introduce tu edad: K

ValueError: invalid literal for int() with base 10…
Error de valor: literal inválido para int() con base 10…

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

print()

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

print(f"Tu edad es: {edad}")

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

print(f"Tu edad es: {edad}")

Introduce tu edad: 32.1
El valor debe ser un número entero.
NameError: name 'edad' is not defined
Error de nombre: el nombre 'edad' no está definido

print()

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

try:
    print(f"Tu edad es: {edad}")
except NameError:
    pass

try:
    edad = int(input("Introduce tu edad: "))
except ValueError:
    print("El valor debe ser un número entero.")

try:
    print(f"Tu edad es: {edad}")
except NameError:
    pass

Introduce tu edad: 32.1
El valor debe ser un número entero.

while True:
    try:
        edad = int(input("Introduce tu edad: "))
        break
    except ValueError:
        print("El valor debe ser un número entero.")
print(f"Tu edad es: {edad}")

while True:
    try:
        edad = int(input("Introduce tu edad: "))
        break
    except ValueError:
        print("El valor debe ser un número entero.")
print(f"Tu edad es: {edad}")

Introduce tu edad: 31.2
El valor debe ser un número entero.
Introduce tu edad: a
El valor debe ser un número entero.
Introduce tu edad: 31
Tu edad es: 31

print("10".isdigit())

print("10".isdigit())

True

print("10.5656".isdigit())

print("10.5656".isdigit())

False

print("abcde".isdigit())

print("abcde".isdigit())

False

# Estado de bandera False por defecto
bandera = False
while not bandera:
    edad = input("Introduzca su edad: ")
    if edad.isdigit():
        print(f"Usted tiene {edad} años.")
        bandera = True # Se valida el estado
    else:
        print("Introduzca un número entero.")

# Estado de bandera False por defecto
bandera = False
while not bandera:
    edad = input("Introduzca su edad: ")
    if edad.isdigit():
        print(f"Usted tiene {edad} años.")
        bandera = True # Se valida el estado
    else:
        print("Introduzca un número entero.")

Introduzca su edad: 32.107
Introduzca un número entero.
Introduzca su edad: Q
Introduzca un número entero.
Introduzca su edad: 32
Usted tiene 32 años.

valor = "Python: El poder de los objetos"
if type(valor) == str:
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

valor = "Python: El poder de los objetos"
if type(valor) == str:
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

El objeto es una cadena.

valor = 10
if type(valor) == str:
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

valor = 10
if type(valor) == str:
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

El objeto no es una cadena: <class 'int'>.

else:
    print(f"El objeto no es una cadena: {type(valor).__name__}.")

else:
    print(f"El objeto no es una cadena: {type(valor).__name__}.")

El objeto no es una cadena: int.

isinstance(objeto, clase)

isinstance(objeto, clase)

type(objeto) == clase

type(objeto) == clase

isinstance(objeto, clase)

isinstance(objeto, clase)

valor = "A"
if isinstance(valor, str):
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

valor = "A"
if isinstance(valor, str):
    print("El objeto es una cadena.")
else:
    print(f"El objeto no es una cadena: {type(valor)}.")

bandera = False
while not bandera:
    contrasena = input("Introduzca la contraseña (mínimo 8 caracteres): ")
    if len(contrasena) >= 8:
        bandera = True
    else:
        print('La contraseña debe tener al menos 8 caracteres.')
print(f"Contraseña establecida: {contrasena}")

bandera = False
while not bandera:
    contrasena = input("Introduzca la contraseña (mínimo 8 caracteres): ")
    if len(contrasena) >= 8:
        bandera = True
    else:
        print('La contraseña debe tener al menos 8 caracteres.')
print(f"Contraseña establecida: {contrasena}")

Introduzca la contraseña (mínimo 8 caracteres):%q5  
La contraseña debe tener al menos 8 caracteres.
Introduzca la contraseña (mínimo 8 caracteres):%q5sdf8/?) 
Contraseña establecida: %q5sdf8/?)

bandera = False
while not bandera:
    try:
        numero = int(input("Escribe un número del 1 al 10: "))
        if numero > 0 and numero < 11:
            bandera = True
        else:
            print("¡Dije un número del 1 al 10!")
    except:
        print("¡Eso no es un valor válido!")
print(f"El número introducido es: {numero}.")

bandera = False
while not bandera:
    try:
        numero = int(input("Escribe un número del 1 al 10: "))
        if numero > 0 and numero < 11:
            bandera = True
        else:
            print("¡Dije un número del 1 al 10!")
    except:
        print("¡Eso no es un valor válido!")
print(f"El número introducido es: {numero}.")

Escribe un número del 1 al 10: a
¡Eso no es un valor válido!
Escribe un número del 1 al 10: 596
¡Dije un número del 1 al 10!
Escribe un número del 1 al 10: 7
El número introducido es: 7.

a = 1
assert a == 0, "El valor no es 0"

a = 1
assert a == 0, "El valor no es 0"

AssertionError: El valor no es 0

a = 0
assert a == 0, "El valor no es 0"

a = 0
assert a == 0, "El valor no es 0"

numeros = [6, 5, 4, 2, 1]

numeros = [6, 5, 4, 2, 1]

numeros = [6, 5, 4, 2, 1]
assert 7 in numeros, "7 no está en la lista."

numeros = [6, 5, 4, 2, 1]
assert 7 in numeros, "7 no está en la lista."

AssertionError: 7 no está en la lista.

numeros = [6, 5, 4, 2, 1]
assert 7 not in numeros, "7 no está en la lista."

numeros = [6, 5, 4, 2, 1]
assert 7 not in numeros, "7 no está en la lista."

numeros = [6, 5, 4, 2, 1]
assert isinstance(numeros, tuple), "El objeto no es una tupla."

numeros = [6, 5, 4, 2, 1]
assert isinstance(numeros, tuple), "El objeto no es una tupla."

AssertionError: El objeto no es una tupla.

def calcular_imc(peso, altura):
    assert peso > 0, "El peso debe ser mayor que cero"
    assert altura > 0, "La altura debe ser mayor que cero"
    imc = peso / (altura ** 2)
    return imc

def calcular_imc(peso, altura):
    assert peso > 0, "El peso debe ser mayor que cero"
    assert altura > 0, "La altura debe ser mayor que cero"
    imc = peso / (altura ** 2)
    return imc

import imc
try:
    peso = float(input("Ingrese su peso en kilogramos: "))
    altura = float(input("Ingrese su altura en metros: "))
    indice_masa_corporal = imc.calcular_imc(peso, altura)
    print(f"Su índice de masa corporal (IMC) es: {round(indice_masa_corporal,2)}")
except ValueError:
    print("Error:Ingrese valores válidos para peso y altura.")

import imc
try:
    peso = float(input("Ingrese su peso en kilogramos: "))
    altura = float(input("Ingrese su altura en metros: "))
    indice_masa_corporal = imc.calcular_imc(peso, altura)
    print(f"Su índice de masa corporal (IMC) es: {round(indice_masa_corporal,2)}")
except ValueError:
    print("Error:Ingrese valores válidos para peso y altura.")

Ingrese su peso en kilogramos: 0
Ingrese su altura en metros: 1.85AssertionError: El peso debe ser mayor que cero

python -O modulo.py

E:\Cursos\Libro>python -O test.py
Ingrese su peso en kilogramos: 0
Ingrese su altura en metros: -10
Su índice de masa corporal (IMC) es: 0.0

a = 0

a = 0

a = 10.56
if not type(a) is int:
    raise TypeError("El valor debe ser int.")

a = 10.56
if not type(a) is int:
    raise TypeError("El valor debe ser int.")

TypeError: El valor debe ser int.

Exception

Exception

class Exception(BaseException):

class Exception(BaseException):

class ExcepcionRango(Exception):
    def __init__(self, minimo, maximo, mensaje = ""):
        super().__init__(mensaje)
        self.minimo = minimo
        self.maximo = maximo

    def validar_rango(self, numero):
        if numero < self.minimo or numero > self.maximo:
            raise ExcepcionRango(
                self.minimo, 
                self.maximo, 
                mensaje=f"Valor fuera de rango: ({self.minimo} - {self.maximo}).")

try:
    num = int(input("Introduce un número entre 0 y 300: "))
    excepcion_rango = ExcepcionRango(0, 300)
    excepcion_rango.validar_rango(num)
    print("El número está dentro del rango permitido.")

except ValueError:
    print("Debe introducir un valor válido.")

except ExcepcionRango as error:
    print(error)

class ExcepcionRango(Exception):
    def __init__(self, minimo, maximo, mensaje = ""):
        super().__init__(mensaje)
        self.minimo = minimo
        self.maximo = maximo

    def validar_rango(self, numero):
        if numero < self.minimo or numero > self.maximo:
            raise ExcepcionRango(
                self.minimo, 
                self.maximo, 
                mensaje=f"Valor fuera de rango: ({self.minimo} - {self.maximo}).")

try:
    num = int(input("Introduce un número entre 0 y 300: "))
    excepcion_rango = ExcepcionRango(0, 300)
    excepcion_rango.validar_rango(num)
    print("El número está dentro del rango permitido.")

except ValueError:
    print("Debe introducir un valor válido.")

except ExcepcionRango as error:
    print(error)

class ExcepcionRango(Exception):
    def __init__(self, minimo, maximo, mensaje = ""):
        super().__init__(mensaje)
        self.minimo = minimo
        self.maximo = maximo

class ExcepcionRango(Exception):
    def __init__(self, minimo, maximo, mensaje = ""):
        super().__init__(mensaje)
        self.minimo = minimo
        self.maximo = maximo

def validar_rango(self, numero):
        if numero < self.minimo or numero > self.maximo:
            raise ExcepcionRango(
                self.minimo, 
                self.maximo, 
                mensaje=f"Valor fuera de rango: ({self.minimo} - {self.maximo}).")

def validar_rango(self, numero):
        if numero < self.minimo or numero > self.maximo:
            raise ExcepcionRango(
                self.minimo, 
                self.maximo, 
                mensaje=f"Valor fuera de rango: ({self.minimo} - {self.maximo}).")

try:
    num = int(input("Introduce un número entre 0 y 300: "))
    excepcion_rango = ExcepcionRango(0, 300)
    excepcion_rango.validar_rango(num)
    print("El número está dentro del rango permitido.")

try:
    num = int(input("Introduce un número entre 0 y 300: "))
    excepcion_rango = ExcepcionRango(0, 300)
    excepcion_rango.validar_rango(num)
    print("El número está dentro del rango permitido.")

except ExcepcionRango as error:
    print(error)

except ExcepcionRango as error:
    print(error)

print()

except ValueError:
    print("Debe introducir un valor válido.")

except ValueError:
    print("Debe introducir un valor válido.")