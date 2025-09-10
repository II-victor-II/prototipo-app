
from datetime import datetime

class Producto:
    def __init__(self, nombre, cantidad, fecha_caducidad):
        self.nombre = nombre
        self.cantidad = cantidad
        self.fecha_caducidad = datetime.strptime(fecha_caducidad, '%Y-%m-%d').date()

    def a_dict(self):
        return {
            "nombre": self.nombre,
            "cantidad": self.cantidad,
            "fecha_caducidad": self.fecha_caducidad.strftime('%Y-%m-%d')
        }