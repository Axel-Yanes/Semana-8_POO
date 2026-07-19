from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """
    Servicio encargado de registrar, validar y listar productos y
    clientes.

    Principio de responsabilidad única (SRP):
    Esta clase administra las colecciones y aplica las reglas del
    sistema. No solicita datos mediante input() ni presenta el
    menú de consola; esa responsabilidad pertenece a main.py.
    """

    def __init__(self, nombre: str) -> None:
        # Identificador descriptivo para el nombre del restaurante
        self.nombre = nombre
        # Una única colección de productos: Producto y Bebida se
        # almacenan juntos, ya que Bebida es una especialización
        # válida de Producto (no se crean listas independientes).
        self._productos: list[Producto] = []
        self._clientes: list[Cliente] = []

    # --- Gestión de productos ---

    def registrar_producto(self, producto: Producto) -> str:
        """
        Registra un producto si su código no está repetido.

        La anotación Producto permite recibir tanto objetos
        Producto como objetos Bebida, sin que el servicio necesite
        preguntar qué tipo concreto de objeto está procesando.
        """
        if self._buscar_producto_por_codigo(producto.codigo) is not None:
            return f"Ya existe un producto con el código {producto.codigo}."
        self._productos.append(producto)
        return f'El producto "{producto.nombre}" fue registrado correctamente.'

    def listar_productos(self) -> list[str]:
        """
        Devuelve la información de todos los productos registrados.

        Principio de sustitución de Liskov (LSP) y polimorfismo:
        Cada objeto responde al mismo método mostrar_informacion(),
        pero Producto y Bebida generan una salida distinta, sin
        utilizar condicionales para distinguir el tipo concreto.
        """
        return [producto.mostrar_informacion() for producto in self._productos]

    # --- Gestión de clientes ---

    def registrar_cliente(self, cliente: Cliente) -> str:
        # Registra un cliente si su identificación no está repetida
        if self._buscar_cliente_por_id(cliente.id_cliente) is not None:
            return (
                "Ya existe un cliente con el ID "
                f"{cliente.id_cliente}."
            )
        self._clientes.append(cliente)
        return f'El cliente "{cliente.nombre}" fue registrado correctamente.'

    def listar_clientes(self) -> list[str]:
        # Retorna la información de todos los clientes registrados
        return [cliente.mostrar_informacion() for cliente in self._clientes]

    # --- Búsquedas internas ---

    def _buscar_producto_por_codigo(self, codigo: str) -> Producto | None:
        # Método de uso interno: busca un producto por su código
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def _buscar_cliente_por_id(self, id_cliente: int) -> Cliente | None:
        # Método de uso interno: busca un cliente por su ID
        for cliente in self._clientes:
            if cliente.id_cliente == id_cliente:
                return cliente
        return None

    def __str__(self) -> str:
        return self.nombre