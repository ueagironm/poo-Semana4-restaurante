# Archivo principal: coordina la creación de objetos y la ejecución del sistema.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Punto de entrada principal del sistema de gestión de restaurante."""
    # Creación del servicio principal
    mi_restaurante = Restaurante("Restaurante El Sabor Amazónico")

    # Creación de objetos Producto
    plato1 = Producto("Encebollado", "Plato fuerte", 4.50)
    plato2 = Producto("Seco de pollo", "Plato fuerte", 5.00)
    bebida1 = Producto("Jugo de maracuyá", "Bebida", 1.75)

    # Uso de un método propio de Producto
    plato2.aplicar_descuento(10)

    # Registro de productos en el servicio Restaurante
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)

    # Creación de objetos Cliente
    cliente1 = Cliente("Carlos Pérez", "0991234567", 3)
    cliente2 = Cliente("María López", "0987654321", 5)

    # Uso de un método propio de Cliente
    cliente2.cambiar_mesa(2)

    # Registro de clientes en el servicio Restaurante
    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # Visualización organizada en consola
    print(f"=== Sistema de Gestión: {mi_restaurante.nombre} ===")
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()