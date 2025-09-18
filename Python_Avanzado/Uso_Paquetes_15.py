def descripcion():
    print("Soy el módulo 1.")

def descripcion():
    print("Soy el módulo 1.")

def descripcion():
    print("Soy el módulo 2.")

def descripcion():
    print("Soy el módulo 2.")

import

import modulo1
def descripcion():
    print("Soy el módulo 2.")
# Llamo a la función del módulo importado
modulo1.descripcion()

import modulo1
def descripcion():
    print("Soy el módulo 2.")
# Llamo a la función del módulo importado
modulo1.descripcion()

Soy el módulo 1.

def descripcion():
    print("Soy el módulo 1.")

def descripcion():
    print("Soy el módulo 1.")

def descripcion():
    print("Soy el módulo 2.")

def descripcion():
    print("Soy el módulo 2.")

import paquete.modulo1, paquete.modulo2
paquete.modulo1.descripcion()
paquete.modulo2.descripcion()

import paquete.modulo1, paquete.modulo2
paquete.modulo1.descripcion()
paquete.modulo2.descripcion()

Soy el módulo 1.
Soy el módulo 2.

paquete.modulo

paquete.modulo

def descripcion():
    print("Soy el módulo 1.")

def suma(a, b):
    return a + b

def descripcion():
    print("Soy el módulo 1.")

def suma(a, b):
    return a + b

# Importa solo la función suma()
from paquete.modulo1 import suma

# Utilizamos la función
operacion = suma(10, 30)

# Imprimimos el resultado
print(operacion)

# Importa solo la función suma()
from paquete.modulo1 import suma

# Utilizamos la función
operacion = suma(10, 30)

# Imprimimos el resultado
print(operacion)

40

import paquete.modulo1, paquete.modulo2

paquete.modulo1.descripcion()
paquete.modulo2.descripcion()

import paquete.modulo1, paquete.modulo2

paquete.modulo1.descripcion()
paquete.modulo2.descripcion()

import paquete.modulo1 as md1
import paquete.modulo2 as md2

md1.descripcion()
md2.descripcion()

import paquete.modulo1 as md1
import paquete.modulo2 as md2

md1.descripcion()
md2.descripcion()

Soy el módulo 1.
Soy el módulo 2.

paquete.subpaquete.modulo

paquete.subpaquete.modulo

def descripcion():
    print("Soy el módulo 3.")

def descripcion():
    print("Soy el módulo 3.")

def descripcion():
    print("Soy el módulo 4.")

def descripcion():
    print("Soy el módulo 4.")

import paquete.subpaquete.modulo3
import paquete.subpaquete.modulo4

paquete.subpaquete.modulo3.descripcion()
paquete.subpaquete.modulo4.descripcion()

import paquete.subpaquete.modulo3
import paquete.subpaquete.modulo4

paquete.subpaquete.modulo3.descripcion()
paquete.subpaquete.modulo4.descripcion()

Soy el módulo 3.
Soy el módulo 4.

import paquete.subpaquete.modulo3 as md3
import paquete.subpaquete.modulo4 as md4

md3.descripcion()
md4.descripcion()

import paquete.subpaquete.modulo3 as md3
import paquete.subpaquete.modulo4 as md4

md3.descripcion()
md4.descripcion()

import nombre_paquete

import nombre_paquete

import paquete

paquete.modulo1.descripcion()

import paquete

paquete.modulo1.descripcion()

AttributeError: module 'paquete' has no attribute 'modulo1'

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

import paquete

import paquete

El paquete llamado 'paquete' ha sido inicializado.

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

def descripcion():
    print("Soy el paquete.")

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

def descripcion():
    print("Soy el paquete.")

import paquete as pqt

pqt.descripcion()

import paquete as pqt

pqt.descripcion()

El paquete llamado 'paquete' ha sido inicializado.
Soy el paquete.

import paquete as pqt

pqt.modulo1.descripcion()

import paquete as pqt

pqt.modulo1.descripcion()

AttributeError: module 'paquete' has no attribute 'modulo1'

import paquete.modulo1, paquete.modulo2

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

def descripcion():
    print("Soy el paquete.")

import paquete.modulo1, paquete.modulo2

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

def descripcion():
    print("Soy el paquete.")

import paquete as pqt

pqt.modulo1.descripcion()

import paquete as pqt

pqt.modulo1.descripcion()

El paquete llamado 'paquete' ha sido inicializado.
Soy el módulo 1.

print()

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

print(f"El paquete llamado '{__name__}' ha sido inicializado.")

El paquete llamado '__main__' ha sido inicializado.

import paquete

import paquete

El paquete llamado 'paquete' ha sido inicializado.

import paquete.modulo1

import paquete.modulo1

print(f"Módulo '{__name__}'.")

print(f"Módulo '{__name__}'.")

Módulo '__main__'.

Módulo 'paquete.modulo1'.

print(f"Código de {__name__} fuera de la zona restringida.")
if __name__ == "__main__":
    print("Ejecutado desde mi propio archivo.")

print(f"Código de {__name__} fuera de la zona restringida.")
if __name__ == "__main__":
    print("Ejecutado desde mi propio archivo.")

Código de __main__ fuera de la zona restringida.
Ejecutado desde mi propio archivo.

import paquete

import paquete

Código de paquete fuera de la zona restringida.

print(f"Código de {__name__} fuera de la zona restringida.")
if __name__ == "__main__":
    print("Ejecutado desde mi propio archivo.")
else:
    print("No se ejecutó el código restringido.")

print(f"Código de {__name__} fuera de la zona restringida.")
if __name__ == "__main__":
    print("Ejecutado desde mi propio archivo.")
else:
    print("No se ejecutó el código restringido.")

import paquete

import paquete

Código de paquete fuera de la zona restringida.
No se ejecutó el código restringido.

from paquete import *modulo1.descripcion()

from paquete import *modulo1.descripcion()

NameError: name 'modulo1' is not defined

from paquete import *
print(dir())

from paquete import *
print(dir())

['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__']

__all__ = [
        'modulo1',
        'modulo2'
]

__all__ = [
        'modulo1',
        'modulo2'
]

from paquete import *
print(dir())

from paquete import *
print(dir())

['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__','modulo1', 'modulo2']

__all__ = [
        'modulo1',
        'modulo2'
        ]

__all__ = [
        'modulo1',
        'modulo2'
        ]

def descripcion():
    print("Soy el módulo 1.")

def descripcion():
    print("Soy el módulo 1.")

from paquete import *
modulo1.descripcion()

from paquete import *
modulo1.descripcion()

Soy el módulo 1.