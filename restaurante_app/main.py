from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Registrar bebida")
    print("3. Registrar cliente")
    print("----------------------------------------")
    print("4. Listar productos")
    print("5. Listar clientes")
    print("----------------------------------------")
    print("6. Salir")


def registrar_producto(restaurante: Restaurante) -> None:
    # Solicita los datos al usuario y crea un objeto Producto
    print("\n--- Registrar producto ---")
    codigo = input("Código del producto: ")
    nombre = input("Nombre del producto: ")
    categoria = input("Categoría del producto: ")

    try:
        precio = float(input("Precio del producto: "))
    except ValueError:
        print("El precio ingresado no es válido.")
        return

    respuesta = input("¿El producto está disponible? (s/n): ").strip().lower()
    disponible = respuesta == "s"

    try:
        producto = Producto(codigo, nombre, categoria, precio, disponible)
        resultado = restaurante.registrar_producto(producto)
        print(resultado)
    except ValueError as error:
        print(f"No se pudo registrar el producto: {error}")


def registrar_bebida(restaurante: Restaurante) -> None:
    # Solicita los datos al usuario y crea un objeto Bebida
    print("\n--- Registrar bebida ---")
    codigo = input("Código de la bebida: ")
    nombre = input("Nombre de la bebida: ")
    categoria = input("Categoría de la bebida: ")

    try:
        precio = float(input("Precio de la bebida: "))
    except ValueError:
        print("El precio ingresado no es válido.")
        return

    try:
        tamano_ml = int(input("Tamaño de la bebida (ml): "))
    except ValueError:
        print("El tamaño ingresado no es válido.")
        return

    respuesta = input("¿La bebida está disponible? (s/n): ").strip().lower()
    disponible = respuesta == "s"

    try:
        bebida = Bebida(codigo, nombre, categoria, precio, tamano_ml, disponible)
        # Bebida se registra en la misma colección de productos,
        # ya que Bebida es una especialización válida de Producto.
        resultado = restaurante.registrar_producto(bebida)
        print(resultado)
    except ValueError as error:
        print(f"No se pudo registrar la bebida: {error}")


def registrar_cliente(restaurante: Restaurante) -> None:
    # Solicita los datos al usuario y crea un objeto Cliente
    print("\n--- Registrar cliente ---")
    try:
        id_cliente = int(input("ID del cliente: "))
    except ValueError:
        print("El ID ingresado no es válido.")
        return

    nombre = input("Nombre del cliente: ")
    correo = input("Correo del cliente: ")

    try:
        cliente = Cliente(id_cliente, nombre, correo)
        resultado = restaurante.registrar_cliente(cliente)
        print(resultado)
    except ValueError as error:
        print(f"No se pudo registrar el cliente: {error}")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n--- Lista de productos ---")
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    for informacion in productos:
        print(informacion)


def listar_clientes(restaurante: Restaurante) -> None:
    print("\n--- Lista de clientes ---")
    clientes = restaurante.listar_clientes()
    if not clientes:
        print("No hay clientes registrados.")
        return
    for informacion in clientes:
        print(informacion)


def main() -> None:
    # Objeto de servicio que administrará productos y clientes
    restaurante = Restaurante("La Receta Casera")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            registrar_bebida(restaurante)
        elif opcion == "3":
            registrar_cliente(restaurante)
        elif opcion == "4":
            listar_productos(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida, intente nuevamente.")


# Punto de inicio del programa
if __name__ == "__main__":
    main()