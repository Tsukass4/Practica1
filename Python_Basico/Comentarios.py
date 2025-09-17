print("!Hola Mundo!") #imprime el texto en la consola.

#print("Esta linea no se ejecutara")
print ("Esta linea se ejecutara") #desactiva partes del codigo

def funcion_larga(): #dividir secciones de codigo
    # Primera sección
    # Esta sección hace esto
    print("Esto es una prueba")
    # Segunda sección
    # Esta sección hace esto otro
    print("La prueba sera:")
    # Tercera sección
    # Esta sección hace otra cosa más
    print("Hola mundo")
print(funcion_larga())

print("Línea 1.") #A la derecha comenta
print("Línea 2.") # Comentario cualquiera
print("Línea 3.")

print("Línea 1.")#A la izquierda anula
# Comentario cualquiera print("Línea 2.")
print("Línea 3.")

# Bucle que itera en sentido decreciente desde 10 hasta 1
for i in range(10, 0, -1):
    print(i)

print("hola") # Imprime hola en la consola

# La función print() imprime un mensaje en la consola. Concretamente, el texto entrecomillado
print("hola")

#Comentarios multilinea
"""
Este es un comentario
multilínea de Python.
Con él, podemos ir
escribiendo múltiples líneas.
"""
#Otra opcion de comentario multilinea
'''
Este es un comentario
multilínea de Python.
Con él, podemos ir
escribiendo múltiples líneas.
'''
#Anula trozos enteros de codigo cin el comentario multilinea
# Este código imprime los números del 1 al 10
for i in range(1, 11):
    print(i)
"""
# Este código está anulado y no se ejecuta
for i in range(10, 0, -1):
    print(i)
"""
#Docstring
""" docstring del módulo """

class Clase:
    """ docstring de la clase """
    def metodo(self):
        """ docstring del método """

    def funcion():
        """ docstring de la función """