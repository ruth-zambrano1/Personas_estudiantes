from mascota import Mascota

class Tortuga(Mascota):
    def __init__(self, nombre, raza, edad, TipoCaparazon):
        super().__init__(nombre, raza, edad)
        self.TipoCaparazon = TipoCaparazon


    def alimentarse(self):
        return f"La tortuga {self.getNombre()} esta comiendo plantas"

    def ruido(self):
        return f"la tortuga se llama {self.getNombre()} no hace ruido"