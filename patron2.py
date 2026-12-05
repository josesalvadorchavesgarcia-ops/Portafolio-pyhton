#PATRON FACTORY CREAR UNA INSTANCIA INDIRECTAMENTE
class Guerrero:
    def atacar(self):
        print("El guerrero utiliza su espada")
class Mago:
    def atacar(self):
        print("El mago utiliza su hechizo")
class Arquero:
    def Atacar(self):
        print("El arquero utiliza sus flechas")

class PersonajeFactory:
    @staticmethod
    def Crear_Personaje(tipo):
        
        if tipo =="guerrero":
            return Guerrero()
        elif tipo =="mago":
            return Mago()
        else:
            return None
personaje= PersonajeFactory.Crear_Personaje("mago")
personaje.atacar()