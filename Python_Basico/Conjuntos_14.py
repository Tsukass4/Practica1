{elemento1, elemento2, elemento3, ...}

{elemento1, elemento2, elemento3, ...}

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

print(set_colores)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

print(set_colores)

{'negro', 'azul', 'rojo', 'verde', 'amarillo', 'naranja', 'rosa'}

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Añade un elemento al set
set_colores.add("marrón")

print(set_colores)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Añade un elemento al set
set_colores.add("marrón")

print(set_colores)

{'rosa', 'rojo', 'negro', 'verde', 'naranja', 'marrón', 'amarillo', 'azul'}

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del set
set_colores.remove("azul")

print(set_colores)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del set
set_colores.remove("azul")

print(set_colores)

{'amarillo', 'rosa', 'verde', 'negro', 'naranja', 'rojo'}

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del setset_colores.remove("cian")print(set_colores)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del setset_colores.remove("cian")print(set_colores)

KeyError: 'cian'

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del set
set_colores.discard("cian")

print(set_colores)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se elimina un valor del set
set_colores.discard("cian")

print(set_colores)

{'amarillo', 'rosa', 'verde', 'negro', 'naranja', 'rojo'}

set_colores = {"rojo", "verde", "azul", "rojo", "blanco", "rojo", "rojo"}
                          
print(set_colores)

set_colores = {"rojo", "verde", "azul", "rojo", "blanco", "rojo", "rojo"}
                          
print(set_colores)

{'rojo', 'verde', 'blanco', 'azul'}

lista_numeros = [10,20,30,40]

set_numeros = {76, 47, lista_numeros}

lista_numeros = [10,20,30,40]

set_numeros = {76, 47, lista_numeros}

TypeError: unhashable type: 'list'.

tupla_numeros = (10,20,30,40)

set_numeros = {76, 47, tupla_numeros}

tupla_numeros = (10,20,30,40)

set_numeros = {76, 47, tupla_numeros}

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se cuentan los elementos
cantidad_elementos = len(set_colores)

print(f"El objeto tiene {cantidad_elementos} elementos.")

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se cuentan los elementos
cantidad_elementos = len(set_colores)

print(f"El objeto tiene {cantidad_elementos} elementos.")

El objeto tiene 7 elementos.

saludo = "Hola"

# Se cuentan los caracteres
cantidad_caracteres = len(saludo)

print(f"El texto tiene {cantidad_caracteres} caracteres.")

saludo = "Hola"

# Se cuentan los caracteres
cantidad_caracteres = len(saludo)

print(f"El texto tiene {cantidad_caracteres} caracteres.")

El texto tiene 4 caracteres.

set_colores = {100, 6578, 54, 4, 56, 2}

# Se busca el valor más bajo del conjunto
valor_minimo = min(set_colores)

print(f"El valor mínimo del conjunto es: {valor_minimo}")

set_colores = {100, 6578, 54, 4, 56, 2}

# Se busca el valor más bajo del conjunto
valor_minimo = min(set_colores)

print(f"El valor mínimo del conjunto es: {valor_minimo}")

El valor mínimo del conjunto es: 2

set_colores = {100, 6578, 54, 4, 56, 2}

# Se busca el valor más alto del conjunto
valor_maximo = max(set_colores)

print(f"El valor máximo del conjunto es: {valor_maximo}")

set_colores = {100, 6578, 54, 4, 56, 2}

# Se busca el valor más alto del conjunto
valor_maximo = max(set_colores)

print(f"El valor máximo del conjunto es: {valor_maximo}")

El valor máximo del conjunto es: 6578

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se busca el color más "pequeño" alfabéticamente
color = min(set_colores)

print(color)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se busca el color más "pequeño" alfabéticamente
color = min(set_colores)

print(color)

amarillo

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se busca el color más "grande" alfabéticamente
color = max(set_colores)

print(color)

set_colores = {"rojo", "verde", "azul", "amarillo", "naranja", "negro", "rosa"}

# Se busca el color más "grande" alfabéticamente
color = max(set_colores)

print(color)

verde

frozenset([elemento1, elemento2, elemento3, ...])

frozenset([elemento1, elemento2, elemento3, ...])

numeros = frozenset([1, 2, 3, 4, 5])
                      
print(numeros)

numeros = frozenset([1, 2, 3, 4, 5])
                      
print(numeros)

frozenset({1, 2, 3, 4, 5})

numeros = frozenset([1, 2, 3, 4, 5])numeros.add(300)

print(numeros)

numeros = frozenset([1, 2, 3, 4, 5])numeros.add(300)

print(numeros)

AttributeError: 'frozenset' object has no attribute 'add'