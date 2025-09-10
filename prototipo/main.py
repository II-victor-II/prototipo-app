from src.controllers.gestor_inventario import GestorInventario

def main():
    app = GestorInventario()
    app.iniciar_aplicacion()

if __name__ == "__main__":
    main()