from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
class Perro(Animal):
    def hablar(self):
        print("Woof!")
class Gato(Animal):
    def hablar(self):
        print("Meow!")
perro = Perro()
perro.hablar()
gato = Gato()
gato.hablar()

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
class Perro(Animal):
    def hablar(self):
        print("Woof!")
class Gato(Animal):
    def hablar(self):
        print("Meow!")
perro = Perro()
perro.hablar()
gato = Gato()
gato.hablar()

Woof!
Meow!

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
class Perro(Animal):
    def correr(self):
        print("Ha empezado a correr.")
perro = Perro()
perro.correr()

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
class Perro(Animal):
    def correr(self):
        print("Ha empezado a correr.")
perro = Perro()
perro.correr()

TypeError: Can't instantiate abstract class Perro without an implementation for abstract method 'hablar'

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
abstracta = Animal()

from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def hablar(self):
        pass
abstracta = Animal()

TypeError: Can't instantiate abstract class Animal without an implementation for abstract method 'hablar'