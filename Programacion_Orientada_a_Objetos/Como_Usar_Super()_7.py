class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")


class UsuariosPremium(Usuarios):
    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10


class UsuariosPremiumPlus(UsuariosPremium):
    participacion_sorteos = 25

class Usuarios:
    tipo_usuario = "Free"
    publicidad = True

    def __init__(self, nid, alias, nombre, apellidos):
        self.nid = nid
        self.alias = alias
        self.nombre = nombre
        self.apellidos = apellidos

    def muestra_datos(self):
        print("El nombre y los apellidos del usuario son: " + self.nombre, self.apellidos)
        print("El ID de usuario es: " + self.nid + ".")
        print("El alias del usuario es: " + self.alias + ".")


class UsuariosPremium(Usuarios):
    tipo_usuario = "Premium"
    publicidad = False
    participacion_sorteos = 10


class UsuariosPremiumPlus(UsuariosPremium):
    participacion_sorteos = 25

class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True

class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True

class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        super().__init__(nid, alias, nombre, apellidos)

class UsuariosPremium(Usuarios):
    def __init__(self, nid, alias, nombre, apellidos, participacion_sorteos, puntos_premios):
        self.participacion_sorteos = participacion_sorteos
        self.puntos_premios = puntos_premios
        self.contenido_premium = True
        super().__init__(nid, alias, nombre, apellidos)