# SISTEMA DE GESTIÓN DE RESTAURANTE
 
## Datos del estudiante

Evelyn Patricia Montes Quinatoa 
 
## Descripción del sistema
 
Este proyecto es un sistema modular de gestión para restaurantes, desarrollado en Python con programación orientada a objetos. Permite administrar el catálogo de productos del menú y el registro de clientes, ofreciendo funciones para agregar, listar y buscar registros de forma sencilla mediante un menú interactivo.

 
## Estructura del proyecto
 
El código se organiza en paquetes y archivos para mantener la claridad y escalabilidad:
 
Repositorio GitHub
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md

### Tecnologías y conceptos aplicados

1. Clase  Producto 
 
- Usa el constructor tradicional  _init_()  para inicializar sus atributos:  nombre ,  categoria ,  precio  y  disponible .
- Se aplica  @property  para acceder a los atributos de forma controlada, y  @setter  para validar la información antes de modificarla:
- No permite nombres o categorías vacías
- Solo acepta precios mayores a cero
- Incluye el método  mostrar_informacion()  para presentar los datos de forma legible.
 
2. Clase  Cliente 
 
- Se implementa con el decorador  @dataclass , que genera automáticamente el constructor, métodos de comparación y representación, simplificando el código para almacenar datos simples:  nombre ,  correo  e  id_cliente .
 
3. Clase  Restaurante 
 
- Administra las colecciones internas de productos y clientes, con métodos para registrar, listar y buscar registros, separando la lógica de negocio de la interacción con el usuario.
 
4. Menú interactivo
 
- El archivo  main.py  presenta un menú de opciones que solicita datos al usuario mediante  input() , crea objetos dinámicamente con esa información y utiliza los métodos del sistema para gestionar los registros.

### Menú interactivo
 
- Se encuentra en el archivo  main.py , es la interfaz principal con la que interactúa el usuario. Muestra un listado de opciones numeradas:
1. Registrar producto
2. Listar productos
3. Buscar producto
4. Registrar cliente
5. Listar clientes
6. Buscar cliente
7. Salir
- Al seleccionar una opción, el sistema solicita los datos necesarios mediante entradas de teclado ( input() ), crea los objetos correspondientes y ejecuta la acción elegida. Funciona en bucle hasta que el usuario elige la opción de salir.
 
## Reflexión
 
Crear objetos a partir de datos ingresados por el usuario es fundamental porque hace que el programa sea flexible y útil: no se limita a funcionar solo con valores escritos de antemano en el código, sino que se adapta a la información real que necesita el usuario en cada momento. Además, al separar la estructura de los datos de la lógica de gestión, se logra un código más ordenado, fácil de corregir y de ampliar con nuevas funciones en el futuro.