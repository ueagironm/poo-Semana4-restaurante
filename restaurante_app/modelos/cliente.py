# Modelo Cliente: representa a una persona que realiza o consume un pedido.


class Cliente:
    """Clase que modela a un cliente del restaurante."""

    def __init__(self, nombre, telefono, mesa):
        # Atributos básicos del cliente
        self.nombre = nombre
        self.telefono = telefono
        self.mesa = mesa

    def cambiar_mesa(self, nueva_mesa):
        """Actualiza el número de mesa asignado al cliente."""
        self.mesa = nueva_mesa

    def __str__(self):
        """Devuelve una representación en texto legible del cliente."""
        return f"Cliente: {self.nombre} | Tel: {self.telefono} | Mesa: {self.mesa}"