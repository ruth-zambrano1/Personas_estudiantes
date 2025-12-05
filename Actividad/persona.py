from estudiantes import Estudiante
from profesor import Profesor

class SistemaAcademico:
    def __init__(self):
        self.estudiantes = []
        self.profesores = []

    def registrar_estudiante(self):
        print("\n--- Registro de Estudiante ---")
        identificacion = input("Identificación: ")
        nombre = input("Nombre: ")
        fecha = input("Fecha de nacimiento: ")

        nuevo = Estudiante(identificacion, nombre, fecha)
        self.estudiantes.append(nuevo)

        print(f"Estudiante {nombre} registrado.\n")

    def registrar_profesor(self):
        print("\n--- Registro de Profesor ---")
        identificacion = input("Identificación: ")
        nombre = input("Nombre: ")
        fecha = input("Fecha de nacimiento: ")
        especialidad = input("Especialidad: ")

        nuevo = Profesor(identificacion, nombre, fecha, especialidad)
        self.profesores.append(nuevo)

        print(f"Profesor {nombre} registrado.\n")

    def ingresar_nota(self):
        if not self.profesores:
            print("No hay profesores registrados.\n")
            return

        if not self.estudiantes:
            print("No hay estudiantes registrados.\n")
            return

        print("\n--- Ingreso de Notas ---")

        print("Profesores:")
        for i, prof in enumerate(self.profesores):
            print(f"{i+1}. {prof.nombre} ({prof.especialidad})")

        prof_index = int(input("Seleccione profesor: ")) - 1
        profesor = self.profesores[prof_index]

        print("\nEstudiantes:")
        for i, est in enumerate(self.estudiantes):
            print(f"{i+1}. {est.nombre}")

        est_index = int(input("Seleccione estudiante: ")) - 1
        estudiante = self.estudiantes[est_index]

        nota = float(input("Nota (0 a 5): "))
        profesor.colocar_nota(estudiante, nota)

        print(f"Nota {nota} agregada a {estudiante.nombre}.\n")

    def mostrar_resultados(self):
        print("\n--- Resultados Académicos ---")
        if not self.estudiantes:
            print("No hay estudiantes.")
            return

        for est in self.estudiantes:
            print(f"Estudiante: {est.nombre}")
            print(f"Notas: {est.notas}")
            print(f"Promedio: {est.promedio():.2f}")
            print(f"Estado: {est.estado()}")
            print("---------------------------")

    def menu(self):
        while True:
            print("\nSISTEMA ACADÉMICO SENA")
            print("1. Registrar estudiante")
            print("2. Registrar profesor")
            print("3. Ingresar nota")
            print("4. Mostrar resultados")
            print("5. Salir")

            op = input("Seleccione una opción: ")

            if op == "1":
                self.registrar_estudiante()
            elif op == "2":
                self.registrar_profesor()
            elif op == "3":
                self.ingresar_nota()
            elif op == "4":
                self.mostrar_resultados()
            elif op == "5":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción inválida.\n")


sistema = SistemaAcademico()
sistema.menu()
