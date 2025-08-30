# Clase padre
class Persona:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrarInfo(self):
        return f"Persona: {self.nombre}"


class Profesor(Persona):  # Herencia
    def __init__(self, nombre, id):
        super().__init__(nombre)
        self.id = id

    def asignarCurso(self, curso):
        curso.profesor = self

    def mostrarInfo(self):  # Polimorfismo
        return f"Profesor: {self.nombre}, ID: {self.id}"


class Estudiante(Persona):  # Herencia
    def __init__(self, nombre, matricula):
        super().__init__(nombre)
        self.matricula = matricula

    def inscribirse(self, curso, fecha):
        return Inscripcion(self, curso, fecha, "Activa")

    def mostrarInfo(self):  # Polimorfismo
        return f"Estudiante: {self.nombre}, Matrícula: {self.matricula}"


class Curso:
    def __init__(self, nombre, codigo, duracion):
        self.nombre = nombre
        self.codigo = codigo
        self.duracion = duracion
        self.profesor = None
        self.inscripciones = []

    def agregarEstudiante(self, estudiante, fecha):
        insc = Inscripcion(estudiante, self, fecha, "Activa")
        self.inscripciones.append(insc)
        return insc

    def asignarProfesor(self, profesor):
        self.profesor = profesor


class Inscripcion:
    def __init__(self, estudiante, curso, fecha, estado):
        self.estudiante = estudiante
        self.curso = curso
        self.fecha = fecha
        self.estado = estado

    def cancelar(self):
        self.estado = "Cancelada"

# ------------------ Ejecución ------------------
if __name__ == "__main__":
    profe = Profesor("Carlos", 1)
    curso = Curso("Programación", "PRG101", 60)
    curso.asignarProfesor(profe)

    est1 = Estudiante("Ana", "2023-001")
    est2 = Estudiante("Luis", "2023-002")

    insc1 = curso.agregarEstudiante(est1, "2025-08-28")
    insc2 = est2.inscribirse(curso, "2025-08-28")

    # Cancelamos la inscripción de Luis
    insc2.cancelar()

    # Polimorfismo: lista de Persona con Profesor y Estudiantes
    personas = [profe, est1, est2]
    for p in personas:
        print(p.mostrarInfo())

    print(f"\nProfesor del curso {curso.nombre}: {curso.profesor.nombre}")
    for insc in curso.inscripciones + [insc2]:  # mostramos también la inscripción de est2
        print(f"Estudiante: {insc.estudiante.nombre}, Estado: {insc.estado}")