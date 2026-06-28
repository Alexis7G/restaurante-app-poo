"""
Modulo: main.py
Punto de arranque del programa. Crea objetos de los modelos
(Producto y Cliente), los agrega al servicio principal (Restaurante)
y muestra la informacion registrada en consola.
"""

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main() -> None:
    # Creacion del objeto principal del servicio
    mi_restaurante = Restaurante(
        nombre="Mariscos El Pacifico",
        direccion="Malecon 2000, Guayaquil"
    )

    # Creacion de objetos Producto
    arroz_marinero: Producto = Producto("Arroz marinero", "Plato fuerte", 9.50)
    camaron_apanado: Producto = Producto("Camaron apanado", "Plato fuerte", 8.75)
    pescado_frito: Producto = Producto("Pescado frito", "Plato fuerte", 7.25)
    ceviche_mixto: Producto = Producto("Ceviche mixto", "Entrada", 8.00)
    jugo_de_maracuya: Producto = Producto("Jugo de maracuya", "Bebida", 1.75)
    encocado_de_camaron: Producto = Producto("Encocado de camaron", "Plato fuerte", 9.00, False)

    # Agregar productos a la lista administrada por el restaurante
    mi_restaurante.agregar_producto(arroz_marinero)
    mi_restaurante.agregar_producto(camaron_apanado)
    mi_restaurante.agregar_producto(pescado_frito)
    mi_restaurante.agregar_producto(ceviche_mixto)
    mi_restaurante.agregar_producto(jugo_de_maracuya)
    mi_restaurante.agregar_producto(encocado_de_camaron)

    # Creacion de objetos Cliente
    cliente_1: Cliente = Cliente("Maria Fernanda Lopez", "0912345678", "0991234567")
    cliente_2: Cliente = Cliente("Jose Antonio Perez", "0923456789", "0987654321")

    # Registrar algunas visitas para mostrar el uso de metodos
    cliente_1.registrar_visita()
    cliente_1.registrar_visita()

    # Agregar clientes a la lista administrada por el restaurante
    mi_restaurante.agregar_cliente(cliente_1)
    mi_restaurante.agregar_cliente(cliente_2)

    # Mostrar informacion registrada de forma organizada
    print(mi_restaurante)
    mi_restaurante.listar_productos()
    mi_restaurante.listar_clientes()

    ingreso_potencial: float = mi_restaurante.calcular_ingreso_potencial()
    print(f"\nIngreso potencial por productos disponibles: ${ingreso_potencial:.2f}")

    clientes_frecuentes: int = mi_restaurante.contar_clientes_frecuentes()
    print(f"Cantidad de clientes frecuentes: {clientes_frecuentes}")


if __name__ == "__main__":
    main()
