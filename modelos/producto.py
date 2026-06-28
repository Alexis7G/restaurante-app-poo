"""
Modulo: producto.py
Contiene la clase Producto, que representa un plato o bebida
disponible en el menu del restaurante.
"""


class Producto:
    """
    Representa un producto (plato o bebida) ofrecido por el restaurante.

    Atributos:
        nombre (str): nombre del producto.
        categoria (str): categoria a la que pertenece (ej. 'Entrada', 'Plato fuerte', 'Bebida').
        precio (float): precio de venta del producto.
        disponible (bool): indica si el producto esta disponible para la venta.
    """

    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, nueva_disponibilidad: bool) -> None:
        """Actualiza la disponibilidad del producto en el menu."""
        self.disponible = nueva_disponibilidad

    def aplicar_descuento(self, porcentaje: float) -> None:
        """Aplica un descuento porcentual al precio del producto."""
        self.precio = round(self.precio - (self.precio * porcentaje / 100), 2)

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f} - {estado}"
