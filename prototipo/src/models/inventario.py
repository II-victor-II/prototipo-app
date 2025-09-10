
import json
from datetime import date
from src.models.producto import Producto

class Inventario:
    def __init__(self, archivo_datos="data/inventario.json"):
        self.archivo_datos = archivo_datos
        self.productos = []
        self.cargar_inventario()

    def cargar_inventario(self):
        try:
            with open(self.archivo_datos, 'r') as file:
                datos = json.load(file)
                self.productos = [Producto(**p) for p in datos]
        except (FileNotFoundError, json.JSONDecodeError):
            self.productos = []

    def guardar_inventario(self):
        with open(self.archivo_datos, 'w') as file:
            lista_dict = [p.a_dict() for p in self.productos]
            json.dump(lista_dict, file, indent=4)

    def agregar_producto(self, producto):
        self.productos.append(producto)
        self.guardar_inventario()

    def obtener_productos(self):
        return self.productos

    def obtener_proximos_a_caducar(self):
        hoy = date.today()
        proximos = [
            p for p in self.productos
            if (p.fecha_caducidad - hoy).days <= 7
        ]
        return proximos