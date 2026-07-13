# Módulo que contiene la clase Restaurante.
#Esta clase administra los productos y clientes registrados dentro del sistema Restaurante.

from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    # Administra los productos y clientes registrados dentro del sistema Restaurante.
    def __init__(self):
        # Lista para almacenar los clientes y productos del restaurante.
        self.clientes = []  # Lista para almacenar los clientes del restaurante.
        self.productos = []  # Lista para almacenar los productos del restaurante.

    # =======================================
    # Métodos para gestionar productos
    # =======================================

    # Registra un producto en la lista de productos del restaurante.
    def registrar_producto(self, producto: Producto):
        self.productos.append(producto)
        print(f"Producto '{producto.nombre}' registrado exitosamente.") 

    # Lista todos los productos registrados en el restaurante.
    def listar_productos(self):
        return self.productos
    
    # Busca un producto por su nombre en la lista de productos del restaurante.
    def buscar_producto(self, nombre: str):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto
        return None

    # =======================================
    # Métodos para gestionar clientes
    # =======================================
    
    # Agrega un cliente a la lista de clientes del restaurante.
    def registrar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)
        print(f"Cliente '{cliente.nombre}' registrado exitosamente.")

    # Lista todos los clientes registrados en el restaurante.
    def listar_clientes(self):
        return self.clientes
    
    # Busca un cliente por su ID en la lista de clientes del restaurante.
    def buscar_cliente(self, id_cliente: str):
        for cliente in self.clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
        return None