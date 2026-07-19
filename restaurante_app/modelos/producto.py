class Producto:
    """
    Representa un producto general del restaurante.

    Principio de responsabilidad única (SRP):
    Esta clase se ocupa únicamente de representar los datos de
    un producto y de validar su información básica. No conoce
    nada sobre el menú de consola ni sobre cómo se administran
    las colecciones del sistema.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool = True,
    ) -> None:
        # El constructor asigna los datos mediante los setters,
        # de modo que las validaciones se apliquen desde la
        # creación del objeto.
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        # Validación: el código del producto no puede estar vacío
        if not valor or valor.strip() == "":
            raise ValueError("El código del producto no puede estar vacío")
        self._codigo = valor

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # Validación: el nombre del producto no puede estar vacío
        if not valor or valor.strip() == "":
            raise ValueError("El nombre del producto no puede estar vacío")
        self._nombre = valor

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        # Validación: la categoría del producto no puede estar vacía
        if not valor or valor.strip() == "":
            raise ValueError("La categoría del producto no puede estar vacía")
        self._categoria = valor

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        # Validación: el precio debe ser mayor que cero
        if valor <= 0:
            raise ValueError("El precio del producto debe ser mayor que cero")
        self._precio = valor

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool) -> None:
        self._disponible = valor

    def mostrar_informacion(self) -> str:
        """
        Devuelve una cadena legible con la información del producto.

        Principio abierto/cerrado (OCP):
        Este método puede ser sobrescrito por clases hijas, como
        Bebida, para ampliar el comportamiento sin necesidad de
        modificar esta implementación de Producto.
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Producto] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"{estado}"
        )

    def __str__(self) -> str:
        return self.mostrar_informacion()