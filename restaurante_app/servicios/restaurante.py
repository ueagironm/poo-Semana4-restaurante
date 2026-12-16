# Servicio Restaurante: administra los productos y clientes del sistema.


class Restaurante:
    """Clase de servicio encargada de gestionar el menú y los clientes."""

    def __init__(self, nombre):
        # Nombre del restaurante y listas para almacenar los registros
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un objeto Producto en el menú del restaurante."""
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema del restaurante."""
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """Muestra en consola todos los productos registrados."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            # Se invoca automáticamente el método __str__() de Producto
            print(f"- {producto}")

    def mostrar_clientes(self):
        """Muestra en consola todos los clientes registrados."""
        print(f"\n--- Clientes atendidos en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            # Se invoca automáticamente el método __str__() de Cliente
            print(f"- {cliente}")