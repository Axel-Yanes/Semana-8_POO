# Sistema de Gestión de Restaurante — Semana 8

## Nombre del estudiante
Axel Dilan Yanes Urbano

## Descripción del sistema
Este proyecto es una versión mejorada del sistema `restaurante_app`, desarrollada en Python aplicando Programación Orientada a Objetos. El sistema permite registrar y listar productos, bebidas y clientes mediante un menú interactivo de consola, creando los objetos a partir de los datos ingresados por el usuario con `input()`. Una clase de servicio llamada `Restaurante` administra todas las colecciones y aplica las validaciones del sistema.

## Estructura del proyecto
```
restaurante_app/
├── modelos/
│   ├── init.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
├── servicios/
│   ├── init.py
│   └── restaurante.py
└── main.py
```
## Responsabilidad de cada clase
- **`Producto`**: representa un producto general del restaurante con los atributos código, nombre, categoría, precio y disponibilidad. Define el método `mostrar_informacion()`.
- **`Bebida`**: hereda de `Producto` e incorpora el atributo `tamano_ml`. Sobrescribe `mostrar_informacion()` para incluir el tamaño en mililitros.
- **`Cliente`**: representa la información de un cliente registrado con los atributos identificación, nombre y correo. No tiene relación de herencia con `Producto`.
- **`Restaurante`**: administra las listas de productos y clientes, registra nuevos objetos, valida que no se repitan códigos ni identificaciones y lista la información almacenada.
- **`main.py`**: presenta el menú interactivo, solicita los datos al usuario, crea los objetos y llama a los métodos del servicio.

## Relación entre Producto y Bebida
La clase `Bebida` hereda de `Producto` porque una bebida es un tipo de producto. Esta relación es válida: `Bebida` reutiliza todos los atributos y validaciones de `Producto` y agrega su propio atributo `tamano_ml`. Gracias a esta relación, ambos objetos pueden almacenarse en la misma lista y responden al mismo método `mostrar_informacion()` con su propia implementación, sin que el servicio necesite distinguir qué tipo de objeto está procesando.

## Principios SRP, OCP y LSP aplicados

**S — Responsabilidad única (SRP):** cada clase tiene una sola razón para cambiar. `Producto`, `Bebida` y `Cliente` representan únicamente entidades del dominio. `Restaurante` administra exclusivamente las colecciones. `main.py` coordina únicamente la interacción por consola.

**O — Abierto/cerrado (OCP):** el sistema está abierto para extenderse y cerrado para modificarse. La clase `Bebida` amplió el sistema sin necesidad de reescribir ninguna línea de `Producto` ni de `Restaurante`.

**L — Sustitución de Liskov (LSP):** un objeto `Bebida` puede utilizarse en cualquier lugar donde se espere un `Producto` sin generar errores ni alterar el comportamiento esperado. Ambas clases se almacenan en la misma lista y responden al mismo método sin condiciones para distinguir el tipo concreto de objeto.

## Instrucciones de ejecución
Para ejecutar el programa es necesario tener Python 3.10 o superior instalado. Desde la carpeta del proyecto se ejecuta el archivo principal con el comando `python main.py`. El sistema iniciará y presentará el menú interactivo en consola.

## Reflexión
Diseñar proyectos mantenibles es importante porque el código necesita crecer y cambiar con el tiempo. Si cada clase tiene una responsabilidad clara, es posible agregar nuevas funcionalidades sin romper lo que ya funciona. En este proyecto, incorporar la clase `Bebida` no requirió modificar ninguna línea de `Producto` ni de `Restaurante`, lo que demuestra que un buen diseño hace el sistema más fácil de mantener y extender.


