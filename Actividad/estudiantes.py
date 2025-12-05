from persona_base import Persona

class Estudiante(Persona):
    def __init__(self, identificacion, nombre, fecha_nacimiento):
        super().__init__(identificacion, nombre, fecha_nacimiento)
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)

    def promedio(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)

    def estado(self):
        prom = self.promedio()
        return "APROBADO" if prom >= 3.0 else "REPROBADO"