class PagoEfectivo:

    def pagar(self, cantidad):
        print("Pago en efectivo:", cantidad)

class PagoTarjeta:

    def pagar(self, cantidad):
        print("Pago con tarjeta:", cantidad)

class Restaurante:

    def __init__(self, metodo_pago):
        self.metodo_pago = metodo_pago
        
        self.platillo={"mesa":"orden"}

    def realizar_pago(self, cantidad,mesa):
        print("se debe pagar",cantidad)
        print("la mesa",mesa,"ordeno",self.platillo[mesa])
        self.metodo_pago.pagar(cantidad)
    def registro_Pedido(self, orden,mesa):
         self.platillo[mesa]=orden

cocinaFeliz = Restaurante(PagoTarjeta())
cocinaFeliz.registro_Pedido("desayuno continental",2)
cocinaFeliz.realizar_pago(100,2)

