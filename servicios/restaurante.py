"""
Modulo: restaurante.py
Contiene la clase Restaurante, que administra las listas de
productos y clientes registrados en el sistema.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Representa el servicio principal del restaurante.
    Administra listas de objetos Producto y Cliente.

    Atributos:
        nombre: str -> nombre comercial del restaurante.
        direccion: str -> direccion fisica del restaurante.
        productos: list -> lista de objetos Producto registrados en el menu.
        clientes: list -> lista de objetos Cliente registrados en el sistema.
    """

    def __init__(self, nombre: str, direccion: str):
        self.nombre = nombre
        self.direccion = direccion
        self.productos: list = []
        self.clientes: list = []

    # ----- Gestion de productos -----

    def agregar_producto(self, producto: Producto) -> None:
        """Agrega un nuevo producto a la lista del menu."""
        self.productos.append(producto)

    def listar_productos(self) -> None:
        """Muestra en consola todos los productos registrados."""
        print(f"\nMenu de {self.nombre}:")
        if not self.productos:
            print("  No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"  - {producto}")

    def calcular_ingreso_potencial(self) -> float:
        """Calcula la suma de precios de los productos disponibles."""
        total: float = 0.0
        for producto in self.productos:
            if producto.disponible:
                total += producto.precio
        return round(total, 2)

    # ----- Gestion de clientes -----

    def agregar_cliente(self, cliente: Cliente) -> None:
        """Agrega un nuevo cliente a la lista de clientes registrados."""
        self.clientes.append(cliente)

    def listar_clientes(self) -> None:
        """Muestra en consola todos los clientes registrados."""
        print(f"\nClientes registrados en {self.nombre}:")
        if not self.clientes:
            print("  No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"  - {cliente}")

    def contar_clientes_frecuentes(self) -> int:
        """Retorna la cantidad de clientes marcados como frecuentes."""
        cantidad: int = 0
        for cliente in self.clientes:
            if cliente.cliente_frecuente:
                cantidad += 1
        return cantidad

    def __str__(self) -> str:
        return (f"Restaurante: {self.nombre} - Direccion: {self.direccion} "
                f"- Productos: {len(self.productos)} - Clientes: {len(self.clientes)}")
