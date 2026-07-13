# Módulo que contiene la clase Producto.
# Esta clase demuestra el uso del constructor tradicional (__init__), @property y @setter.

class Producto:
    # Representa un producto del restaurante con su información básica.
    def __init__(self, nombre: str, categoria: str, precio: float, disponible: bool = True):

        # Inicializa un producto con su nombre, categoría, precio y disponibilidad.
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible
    
    # Verifican que el nombre no esté vacío.
    @property
    def nombre(self) -> str:
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor: str):
        if not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor.strip()

    # Verifican que la categoría no esté vacía. 
    @property
    def categoria(self) -> str:
        return self._categoria                  
    
    @categoria.setter
    def categoria(self, valor: str) -> str:
        if not valor.strip():
            raise ValueError("La categoría del producto no puede estar vacía.")
        self._categoria = valor.strip()

    # Verifican que el precio no sea negativo.
    @property
    def precio(self) -> float:
        return self._precio
    
    @precio.setter
    def precio(self, valor: float):
        if valor <= 0:
            raise ValueError("El precio del producto debe ser mayor a cero y no puede ser negativo.")
        self._precio = valor

    # Verifican que el producto esté disponible o no.
    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, estado: bool):
        self._disponible = estado

    def mostrar_informacion(self) -> str:
        estado = "Si esta disponible" if self.disponible else "No esta disponible"
        return f"Nombre: {self.nombre}, Categoría: {self.categoria}, Precio: ${self.precio:.2f}, Disponible: {estado}"