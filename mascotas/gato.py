from mascota import Mascota

class Gato(Mascota):
    def __init__(self, nombre, raza, edad, pelo):
        super().__init__(nombre, raza, edad)
        self.pelo = pelo
    def maullar(self):
        return f"el gato {self.getNombre()} esta maullando"
    def alimentarse(self):
        return f"el gato {self.getNombre()} esta comiendo croquetas"
    def ruido(self):
        return f"El gato llamado {self.getNombre()} esta maullando"
    