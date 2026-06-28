"""
Modulo: cliente.py
Contiene la clase Cliente, que representa a una persona
registrada en el sistema del restaurante.
"""


class Cliente:
    """
    Representa a un cliente registrado en el restaurante.

    Atributos:
        nombre_completo (str): nombre completo del cliente.
        cedula (str): numero de identificacion del cliente.
        telefono (str): numero de contacto del cliente.
        cliente_frecuente (bool): indica si el cliente pertenece al programa de fidelidad.
        visitas_registradas (int): cantidad de visitas registradas del cliente.
    """

    def __init__(self, nombre_completo: str, cedula: str, telefono: str,
                 cliente_frecuente: bool = False):
        self.nombre_completo = nombre_completo
        self.cedula = cedula
        self.telefono = telefono
        self.cliente_frecuente = cliente_frecuente
        self.visitas_registradas: int = 0

    def registrar_visita(self) -> None:
        """Incrementa el contador de visitas del cliente."""
        self.visitas_registradas += 1
        if self.visitas_registradas >= 5:
            self.cliente_frecuente = True

    def __str__(self) -> str:
        tipo = "Frecuente" if self.cliente_frecuente else "Regular"
        return (f"{self.nombre_completo} (CI: {self.cedula}) - Tel: {self.telefono} "
                f"- {tipo} - Visitas: {self.visitas_registradas}")
