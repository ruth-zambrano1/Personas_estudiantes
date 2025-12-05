from persona_base import Persona

class Profesor(Persona):
    def __init__(self, identificacion, nombre, fecha_nacimiento, especialidad):
        super().__init__(identificacion, nombre, fecha_nacimiento)
        self.especialidad = especialidad

    def colocar_nota(self, estudiante, nota):
        estudiante.agregar_nota(nota)
