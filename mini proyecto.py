class Producto:
    def __init__(self,nombre,codigo,precio,existencias):
        self.nombre =nombre
        self.codigo=codigo
        self.__precio = precio
        self.__existencias = existencias

    def mostrar_info(self):
        print("Codigo:", self.codigo)
        print("Producto:", self.nombre)
        print("Precio:$", self.__precio)
        print("Existencias:", self.__existencias)
        
    def obtener_precio(self):
        return self.__precio

    def actualizar_precio(self, nuevo_precio):
        if nuevo_precio >= 0:
            self.__precio = nuevo_precio
        else:
            print("Cantidad no válida")
    def obtener_cantidad(self):
        return self.__cantidad

    def actualizar_existencia(self, nueva_existencia):
        if nueva_existencia >= 0:
            self.__cantidad = nueva_existencia
        else:
            print("Cantidad no válida")
            
    def _str_(self):
        return f"Nombre:{self.nombre} ${self.__precio}"
    
    def _add_(self, otro):
        return self.__precio + otro.mostrarprecio
            
            
class Electronico(Producto):
    def __init__(self, codigo, nombre, precio, cantidad, garantia):
        super().__init__(codigo, nombre, precio, cantidad)
        self.garantia = garantia

    def mostrar_info(self):
        super().mostrar_info()
        print("la garantia es de:", self.garantia, "meses")
            
class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print("Producto agregado correctamente")

    def mostrar_productos(self):
        print("=== INVENTARIO ===")
        for producto in self.productos:
            producto.mostrar_info()
            


Tienda=Inventario()
Tienda.agregar_producto(Electronico("Pantalla plana","A02",40,10000,6))
Tienda.agregar_producto(Electronico("Lavadora","A409",30,8000,6))
Tienda.agregar_producto(Electronico("Licuadora","D937",30,2000,6))

Tienda.mostrar_productos()

Tienda.productos[1].mostrar_info()