{clave1: valor1, clave2: valor2, clave3: valor3, ...}

{clave1: valor1, clave2: valor2, clave3: valor3, ...}

nombre = "Enrique"

nombre = "Enrique"

"nombre" : "Enrique"

"nombre" : "Enrique"

clave : valor

clave : valor

camiseta = ["rojo", "L", 100, 10]

camiseta = ["rojo", "L", 100, 10]

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Obtiene el valor asociado a la clave "color"
dato_obtenido = camiseta["color"]

# Vemos el resultado
print(dato_obtenido)

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Obtiene el valor asociado a la clave "color"
dato_obtenido = camiseta["color"]

# Vemos el resultado
print(dato_obtenido)

rojo

print()

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

print(camiseta["material"])

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

print(camiseta["material"])

KeyError: 'material'

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Comprobamos el stock
print(f"Hay {camiseta['unidades']} unidades en el almacén.")

# Se modifica el valor de "unidades"
camiseta['unidades'] = 25

# Comprobamos el stock de nuevo
print(f"Hay {camiseta['unidades']} unidades en el almacén.")

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Comprobamos el stock
print(f"Hay {camiseta['unidades']} unidades en el almacén.")

# Se modifica el valor de "unidades"
camiseta['unidades'] = 25

# Comprobamos el stock de nuevo
print(f"Hay {camiseta['unidades']} unidades en el almacén.")

Hay 10 unidades en el almacén.
Hay 25 unidades en el almacén.

print()

print()

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se crea un nuevo par clave-valor en el diccionario
camiseta["material"] = "100% Algodón"

print(camiseta)

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se crea un nuevo par clave-valor en el diccionario
camiseta["material"] = "100% Algodón"

print(camiseta)

{'color': 'rojo', 'talla': 'L', 'precio': 100, 'unidades': 10, 'material': '100% Algodón'}

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se elimina una clave y su valor asociado
del camiseta["color"]

print(camiseta)

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se elimina una clave y su valor asociado
del camiseta["color"]

print(camiseta)

{'talla': 'L', 'precio': 100, 'unidades': 10}

del camiseta

del camiseta

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se elimina todo el diccionario
del camiseta

print(camiseta)

camiseta = {
"color" : "rojo",
"talla" : "L",
"precio" : 100,
"unidades" : 10
}

# Se elimina todo el diccionario
del camiseta

print(camiseta)

NameError: name 'camiseta' is not defined.

print()