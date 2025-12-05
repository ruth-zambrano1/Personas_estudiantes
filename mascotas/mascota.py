class Mascota:
    def __init__(self, nombre, raza, edad):
        self._nombre = nombre
        self._raza = raza
        self._edad = edad

    def getRaza(self):
        return self._raza

    def setRaza(self, valor):
        self._raza = valor

    def getNombre(self):
        return self._nombre

    def setNombre(self, valor):
        self._nombre = valor

    def alimentarse(self):
        pass

    def ruido(self):
        pass
    