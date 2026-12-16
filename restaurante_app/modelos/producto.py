# Modelo Producto: representa un plato o bebida disponible en el restaurante.


class Producto:
    """Clase que modela un producto del menú del restaurante."""

    def __init__(self, nombre, categoria, precio):
        # Atributos básicos del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def aplicar_descuento(self, porcentaje):
        """Reduce el precio del producto según un porcentaje dado."""
        if 0 < porcentaje < 100:
            self.precio = self.precio * (1 - porcentaje / 100)

    def __str__(self):
        """Devuelve una representación en texto legible del producto."""
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"