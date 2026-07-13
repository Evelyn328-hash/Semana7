# Clase implementando el uso del constructor @dataclass 
from dataclasses import dataclass

# Representa un cliente del restaurante con su información básica
@dataclass
class Cliente:
    # Representa un cliente dentro del restaurante con su información básica.
    nombre: str
    email: str
    id_cliente: str

    # Método para mostrar la información del cliente
    def mostrar_informacion(self) -> str:
        # Devuelve la informacion del cliente en un formato legible.
        return f"Nombre: {self.nombre}, Email: {self.email}, ID Cliente: {self.id_cliente}"