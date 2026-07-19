class Cliente:
    """
    Representa a un cliente registrado en el restaurante.

    Principio de responsabilidad única (SRP):
    Esta clase únicamente representa la información de un cliente.
    No se relaciona mediante herencia con Producto, ya que un
    cliente no es un tipo de producto.
    """

    def __init__(self, id_cliente: int, nombre: str, correo: str) -> None:
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.correo = correo

    @property
    def id_cliente(self) -> int:
        return self._id_cliente

    @id_cliente.setter
    def id_cliente(self, valor: int) -> None:
        # Validación: el ID del cliente debe ser un valor positivo
        if valor <= 0:
            raise ValueError("El ID del cliente debe ser un valor positivo")
        self._id_cliente = valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # Validación: el nombre del cliente no puede estar vacío
        if not valor or valor.strip() == "":
            raise ValueError("El nombre del cliente no puede estar vacío")
        self._nombre = valor

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        # Validación: el correo debe tener un formato mínimamente válido
        if not valor or "@" not in valor:
            raise ValueError("El correo del cliente no es válido")
        self._correo = valor

    def mostrar_informacion(self) -> str:
        # Retorna una cadena de texto legible con los datos del cliente
        return (
            f"ID: {self.id_cliente} | "
            f"Nombre: {self.nombre} | "
            f"Correo: {self.correo}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()