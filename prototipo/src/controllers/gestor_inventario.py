
from src.models.inventario import Inventario
from src.models.producto import Producto
from src.views.interfaz_cli import InterfazCLI

class GestorInventario:
    def __init__(self):
        self.inventario = Inventario()
        self.interfaz = InterfazCLI()

    def iniciar_aplicacion(self):
        while True:
            opcion = self.interfaz.mostrar_menu()
            if opcion == '1':
                self.agregar_producto()
            elif opcion == '2':
                self.mostrar_inventario()
            elif opcion == '3':
                self.mostrar_proximos_a_caducar()
            elif opcion == '4':
                print("Saliendo de la aplicación...")
                break
            else:
                print("Opción no válida. Inténtelo de nuevo.")

    def agregar_producto(self):
        try:
            nombre, cantidad, fecha_caducidad = self.interfaz.pedir_datos_producto()
            nuevo_producto = Producto(nombre, cantidad, fecha_caducidad)
            self.inventario.agregar_producto(nuevo_producto)
            print("Producto agregado con éxito.")
        except ValueError:
            print("Error: El formato de la fecha no es válido o la cantidad no es un número.")
            
    def mostrar_inventario(self):
        productos = self.inventario.obtener_productos()
        self.interfaz.mostrar_productos(productos)

    def mostrar_proximos_a_caducar(self):
        productos = self.inventario.obtener_proximos_a_caducar()
        self.interfaz.mostrar_productos(productos)