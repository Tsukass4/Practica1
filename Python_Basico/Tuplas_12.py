(elemento1, elemento2, elemento3, .)

(elemento1, elemento2, elemento3, .)

tupla_colores = ("rojo", "verde", "azul")

tupla_colores = ("rojo", "verde", "azul")

print()

tupla_colores = ("rojo", "verde", "azul")
                        
# Se imprime toda la tupla
print(tupla_colores)

tupla_colores = ("rojo", "verde", "azul")
                        
# Se imprime toda la tupla
print(tupla_colores)

('rojo', 'verde', 'azul')

tupla_colores = ("rojo", "verde", "azul")

# Se imprime la posición 2 del índice
print(tupla_colores[2])

tupla_colores = ("rojo", "verde", "azul")

# Se imprime la posición 2 del índice
print(tupla_colores[2])

azul

tupla_colores = ("rojo", "verde", "azul")
tupla_colores.pop()

tupla_colores = ("rojo", "verde", "azul")
tupla_colores.pop()

AttributeError: 'tuple' object has no attribute 'pop'

tupla_colores = ("rojo", "verde", "azul")

# Se busca la posición de índice de un elemento
print(tupla_colores.index("rojo"))

tupla_colores = ("rojo", "verde", "azul")

# Se busca la posición de índice de un elemento
print(tupla_colores.index("rojo"))

0

tupla_colores = ("rojo", "verde", "azul", "rojo", "amarillo")

# Se cuentan las veces que está el elemento
print(tupla_colores.count("rojo"))

tupla_colores = ("rojo", "verde", "azul", "rojo", "amarillo")

# Se cuentan las veces que está el elemento
print(tupla_colores.count("rojo"))

2

# Tupla para desempaquetar
numeros = (10, 20, 30, 40)

# Desempaquetado en variables
numero_1, numero_2, numero_3, numero_4, = numeros

# Comprobamos el resultado
print(numero_1)
print(numero_2)
print(numero_3)
print(numero_4)

# Tupla para desempaquetar
numeros = (10, 20, 30, 40)

# Desempaquetado en variables
numero_1, numero_2, numero_3, numero_4, = numeros

# Comprobamos el resultado
print(numero_1)
print(numero_2)
print(numero_3)
print(numero_4)

10
20
30
40

# Tupla para desempaquetar
numeros = (10, 20, 30, 40)

# Desempaquetado en variablesnumero_1, numero_2= numeros

# Tupla para desempaquetar
numeros = (10, 20, 30, 40)

# Desempaquetado en variablesnumero_1, numero_2= numeros

ValueError: too many values to unpack (expected 2)

# Tupla con varios valores
numeros = (10, 20, 30, 40)

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros

# Resultado
print(numero_1)
print(numero_2)
print(resto)

# Tupla con varios valores
numeros = (10, 20, 30, 40)

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros

# Resultado
print(numero_1)
print(numero_2)
print(resto)

10
20
[30, 40]

# Tupla con varios valores
numeros = (10, 20, 30, 40)

# Lista vacía para almacenar valores restantes
resto = []

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros

# Resultado
print(numero_1)
print(numero_2)
print(resto)

# Tupla con varios valores
numeros = (10, 20, 30, 40)

# Lista vacía para almacenar valores restantes
resto = []

# Desempaquetado con una variable para capturar el exceso de valores
numero_1, numero_2, *resto = numeros

# Resultado
print(numero_1)
print(numero_2)
print(resto)

10
20
[30, 40]