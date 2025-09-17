10 + 46 + 58 # En python se respeta el orden sumando de izquierda a derecha de dos en dos.
10 + 46 = 56
56 + 58 = 114 # Asi quedaria la operacion del principio

print (20 + 50) # Se imprime el resultado de la suma

# Otra opcion para imprimir el resultado de una suma 
operacion = 20 + 50 # Calcula y guarda el resultado
print(operacion) # Imprime el resultado

# Operacion de resta
operacion = 10 - 4 # Calcula y guarda el resultado
print(operacion) # Imprime el resultado

# Operacion de multiplicacion
operacion = 10 * 4 # Calcula y guarda el resultado
print(operacion) # Imprime el resultado

# Operacion de division
operacion = 10 / 3 # Calcula y guarda el resultado
print(operacion) # Imprime el resultado

# Operacion multiple y mixta
operacion = 100 * 98 + 65 * 2 - 10 / 5 # Calcula y guarda el resultado respetando la prioridad de cada operando
print(operacion) # Imprime el resultado 

# Operaciones con nombres de variables
# Declaración de dos variables numéricas
numero1 = 100
numero2 = 500
resultado = numero1 + numero2 # Calcula el resultado de la suma de los dos valores
print(resultado) # Imprime el resultado

# Operador Modulo (%)
# Declaramos dos variables numéricas
numero1 = 10 # Dividendo
numero2 = 3 # Divisor
# Calculamos el cociente y el resto de la división
cociente = numero1 / numero2 # División normal
resto = numero1 % numero2 # División módulo
# Imprimimos el cociente y el resto
print("Cociente:", cociente)
print("Resto:", resto)

# Otro ejemplo de operador modulo con numeros enteros 
numero1 = 7
numero2 = 3
resto = numero1 % numero2
print("Resto:", resto)

# Ejemplo de operador modulo con numeros con decimales
numero1 = 7.675
numero2 = 3
resto = numero1 % numero2
print("Resto:", resto)

#Operador division entera (//)
# Declaramos dos variables numéricas
numero1 = 10 # Dividendo
numero2 = 3 # Divisor
# Calculamos la división
division = numero1 / numero2
division_entera = numero1 / numero2
# Imprimimos los resultados
print(division)
print(division_entera)

#Calculadora de la media de edades
# Lista con edades
edades = [15, 26, 54, 22, 17, 50, 33, 32]
# Obtener la suma de las edades
suma_edades = sum(edades)
# Obtener el número total de edades
numero_edades = len(edades)
# Calcular la media
media = suma_edades / numero_edades
# Imprimir los resultados
print("En total hay:", numero_edades, "edades en la media.")
print("La edad media de todas ellas es:", media)