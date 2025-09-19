# Se crea la clase.
class NinjaPrincipal:
    HP = 100
    resistencia = 50
    XP = 1

    def game_over(self):
        print('Game over')

# Se crea el objeto ninja a partir de la clase.
ninja = NinjaPrincipal()

# Se crea el objeto ninja_enemigo a partir de la clase NinjaPrincipal.
ninja_enemigo = NinjaPrincipal()

# Se le asigna un valor diferente del valor por defecto al atributo HP.
ninja_enemigo.HP = 25
print(ninja_enemigo.HP)

# Se crea la clase.
class NinjaPrincipal:
    HP = 100
    resistencia = 50
    XP = 1

    def game_over(self):
        print('Game over')

# Se crea el objeto ninja a partir de la clase.
ninja = NinjaPrincipal()

# Se crea el objeto ninja_enemigo a partir de la clase NinjaPrincipal.
ninja_enemigo = NinjaPrincipal()

# Se le asigna un valor diferente del valor por defecto al atributo HP.
ninja_enemigo.HP = 25
print(ninja_enemigo.HP)

25

class Ninjas:
    def __init__(self, hp, resistencia, xp, vidas):
        self.hp = hp
        self.resistencia = resistencia
        self.xp = xp
        self.vidas = vidas
    def game_over(self):
        print('Game over')

class Ninjas:
    def __init__(self, hp, resistencia, xp, vidas):
        self.hp = hp
        self.resistencia = resistencia
        self.xp = xp
        self.vidas = vidas
    def game_over(self):
        print('Game over')

ninja_enemigo = Ninjas()
ninja_enemigo.HP = 25
ninja_enemigo.resistencia = 10
ninja_enemigo.vidas = 1
print(ninja_enemigo.HP, ninja_enemigo.resistencia, ninja_enemigo.vidas)

ninja_enemigo = Ninjas()
ninja_enemigo.HP = 25
ninja_enemigo.resistencia = 10
ninja_enemigo.vidas = 1
print(ninja_enemigo.HP, ninja_enemigo.resistencia, ninja_enemigo.vidas)

ninja_principal = Ninjas(100, 50, 1, 3)

ninja_principal = Ninjas(100, 50, 1, 3)

ninja_principal = Ninjas(100, 50, 1, 3)
ninja_principal.salto = True

ninja_principal = Ninjas(100, 50, 1, 3)
ninja_principal.salto = True