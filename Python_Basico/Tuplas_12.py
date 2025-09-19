(elemento1, elemento2, elemento3, .)

(elemento1, elemento2, elemento3, .)

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

print() # Imprime el valor en la consola

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable
                        
# Se imprime toda la tupla
print(tupla_colores) # Imprime el valor en la consola

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable
                        
# Se imprime toda la tupla
print(tupla_colores) # Imprime el valor en la consola

('rojo', 'verde', 'azul')

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

# Se imprime la posición 2 del índice
print(tupla_colores[2]) # Imprime el valor en la consola

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

# Se imprime la posición 2 del índice
print(tupla_colores[2]) # Imprime el valor en la consola

azul

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable
tupla_colores.pop()

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable
tupla_colores.pop()

AttributeError: 'tuple' object has no attribute 'pop'

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

# Se busca la posición de índice de un elemento
print(tupla_colores.index("rojo")) # Imprime el valor en la consola

tupla_colores = ("rojo", "verde", "azul") # Asignación de valor a una variable

# Se busca la posición de índice de un elemento
print(tupla_colores.index("rojo")) # Imprime el valor en la consola

0

tupla_colores = ("rojo", "verde", "azul", "rojo", "amarillo") # Asignación de valor a una variable

# Se cuentan las veces que está el elemento
print(tupla_colores.count("rojo")) # Imprime el valor en la consola

tupla_colores = ("rojo", "verde", "azul", "rojo", "amarillo") # Asignación de valor a una variable

# Se cuentan las veces que está el elemento
print(tupla_colores.count("rojo")) # Imprime el valor en la consola

2

# Tupla para desempaquetar
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado en variables
numero_1, numero_2, numero_3, numero_4, = numeros # Asignación de valor a una variable

# Comprobamos el resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(numero_3) # Imprime el valor en la consola
print(numero_4) # Imprime el valor en la consola

# Tupla para desempaquetar
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado en variables
numero_1, numero_2, numero_3, numero_4, = numeros # Asignación de valor a una variable

# Comprobamos el resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(numero_3) # Imprime el valor en la consola
print(numero_4) # Imprime el valor en la consola

10
20
30
40

# Tupla para desempaquetar
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado en variablesnumero_1, numero_2= numeros

# Tupla para desempaquetar
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado en variablesnumero_1, numero_2= numeros

ValueError: too many values to unpack (expected 2)

# Tupla con varios valores
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros # Asignación de valor a una variable

# Resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(resto) # Imprime el valor en la consola

# Tupla con varios valores
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros # Asignación de valor a una variable

# Resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(resto) # Imprime el valor en la consola

10
20
[30, 40]

# Tupla con varios valores
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Lista vacía para almacenar valores restantes
resto = [] # Asignación de valor a una variable

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros # Asignación de valor a una variable

# Resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(resto) # Imprime el valor en la consola

# Tupla con varios valores
numeros = (10, 20, 30, 40) # Asignación de valor a una variable

# Lista vacía para almacenar valores restantes
resto = [] # Asignación de valor a una variable

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros # Asignación de valor a una variable

# Resultado
print(numero_1) # Imprime el valor en la consola
print(numero_2) # Imprime el valor en la consola
print(resto) # Imprime el valor en la consola

10
20
[30, 40]