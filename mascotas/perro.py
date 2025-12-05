from  mascota import Mascota

class Perro(Mascota):

    def __init__(self, nombre, raza, edad, tipoDePelo):
        super().__init__(nombre, raza, edad)
        self.tipoDePelo = tipoDePelo
    def ladrar(self):
        print("estoy ladrando ", self.getNombre())

    def correr(self):
        print("estoy corriendo", self.getNombre())


    def alimentarse(self):
        return f"el perro {self.getNombre()} esta comiendo carne"

    def ruido(self):
        return f"El perro llamado {self.getNombre()} esta grulle"
        