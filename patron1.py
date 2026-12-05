class Configuracion:
    instancia = None
    direccion = "129.10.0.1"
    
    def __new__(cls):
        cls.instancia is None
        cls.instancia = super().__new__(cls)
        
        return cls.instancia
    def mostrarDirecccion(self):
        print(direccion)
    def modificarDireccion(self,direccion):
        self.direccion = direccion
        
    #PROGRAMA PRINCIPAL

config1= Configuracion()
config2= Configuracion()

print(config1.direccion)
print(config2.direccion)

config1.modificarDireccion("129.10.0.2")
print(config1.modificarDireccion)
print(config2.modificarDireccion)