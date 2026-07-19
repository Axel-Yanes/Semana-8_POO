from modelos.producto import Producto


class Bebida(Producto):
    """
    Representa una bebida del restaurante.

    Principio abierto/cerrado (OCP):
    Bebida amplía el sistema mediante herencia, agregando el
    tamaño en mililitros como atributo propio, sin modificar el
    funcionamiento de Producto ni de la clase de servicio.

    Principio de sustitución de Liskov (LSP):
    Un objeto Bebida puede utilizarse en cualquier lugar donde se
    espere un Producto (por ejemplo, en la colección de productos
    del restaurante) sin generar errores ni alterar el
    comportamiento esperado.
    """

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano_ml: int,
        disponible: bool = True,
    ) -> None:
        super().__init__(codigo, nombre, categoria, precio, disponible)
        self.tamano_ml = tamano_ml

    @property
    def tamano_ml(self) -> int:
        return self._tamano_ml

    @tamano_ml.setter
    def tamano_ml(self, valor: int) -> None:
        # Validación: el tamaño de la bebida debe ser mayor que cero
        if valor <= 0:
            raise ValueError("El tamaño de la bebida debe ser mayor que cero")
        self._tamano_ml = valor

    def mostrar_informacion(self) -> str:
        """
        Sobrescribe el método de Producto para incluir el tamaño
        de la bebida, conservando el mismo tipo de retorno (una
        cadena de texto), lo que permite que Restaurante trate a
        Producto y Bebida de manera uniforme (polimorfismo).
        """
        estado = "Disponible" if self.disponible else "No disponible"
        return (
            f"[Bebida] Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self.tamano_ml} ml | "
            f"{estado}"
        )