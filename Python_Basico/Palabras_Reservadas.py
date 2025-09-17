# Hay ciertas palabras reservadas que no se pueden usar como variables normales
# global = 10 # Te marca error
variable_global = 10 # De esta manera si es valido 

#Las palabras reservadas son las siguientes 
import keyword
print ("Las palabras reservadas son:")
print (keyword.kwlist)

#hay otras palabras reservadas denominadas blandas
match = 10 # la palabra en si es reservadas, pero se puede usar como variable para evitar conflictos con codigos antiguos

