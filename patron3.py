#Patron Observador
class Alumno:
    def notificar(self, mensaje):
        print("Notificación:", mensaje)

class SistemaEscolar:

    def __init__(self):
        self.alumnos = []

    def agregar_alumno(self, alumno):
        self.alumnos.append(alumno)

    def publicar_calificacion(self, materia):

        for alumno in self.alumnos:
            alumno.notificar(
                "Nueva calificación en " + materia
            )
#**** Programa principal ****
sistema = SistemaEscolar()
alumno1 = Alumno()
alumno2 = Alumno()

sistema.agregar_alumno(alumno1)
sistema.agregar_alumno(alumno2)

sistema.publicar_calificacion("Programación")