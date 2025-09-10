
class InterfazCLI:
    def mostrar_menu(self):
        print("\n--- Gestión de Inventario ---")
        print("1. Agregar producto")
        print("2. Mostrar inventario completo")
        print("3. Mostrar productos próximos a caducar")
        print("4. Salir")
        return input("Seleccione una opción: ")

    def pedir_datos_producto(self):
        nombre = input("Nombre del producto: ")
        cantidad = int(input("Cantidad: "))
        fecha_caducidad = input("Fecha de caducidad (YYYY-MM-DD): ")
        return nombre, cantidad, fecha_caducidad

    def mostrar_productos(self, productos):
        if not productos:
            print("\nNo hay productos en esta lista.")
            return

        print("\n--- Listado de Productos ---")
        for p in productos:
            print(f"Producto: {p.nombre} | Cantidad: {p.cantidad} | Caduca el: {p.fecha_caducidad}")