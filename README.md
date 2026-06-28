# Sistema de Gestión de Restaurante "Mariscos El Pacífico"

**Nombre completo del estudiante:** Alexis Gustavo Gualan Gualan
**Asignatura:** Programación Orientada a Objetos
**Tarea:** Semana 5 — Aplicación de identificadores y tipos de datos en un proyecto Python modular

## Descripción del sistema

Este proyecto implementa un sistema básico de gestión de un restaurante utilizando
Programación Orientada a Objetos en Python. El sistema permite registrar productos
(platos y bebidas) y clientes, administrarlos mediante una clase de servicio
(`Restaurante`) y mostrar la información registrada en consola desde un punto de
arranque único (`main.py`).

El proyecto demuestra el uso de:
- Identificadores descriptivos en clases, atributos, métodos, archivos y carpetas.
- Convenciones de nombres de Python (`PascalCase` para clases y `snake_case` para
  variables, atributos y métodos).
- Tipos de datos básicos (`str`, `int`, `float`, `bool`).
- Listas como tipo de dato compuesto para administrar varios objetos.
- El constructor `__init__()` y el método especial `__str__()`.
- Importaciones entre archivos dentro de un proyecto organizado en módulos.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

## Descripción de las clases

### `Producto` (modelos/producto.py)
Representa un plato o bebida disponible en el menú del restaurante.

| Atributo      | Tipo de dato | Descripción                                   |
|---------------|--------------|------------------------------------------------|
| `nombre`      | `str`        | Nombre del producto.                          |
| `categoria`   | `str`        | Categoría del producto (entrada, plato fuerte, bebida, postre). |
| `precio`      | `float`      | Precio de venta del producto.                 |
| `disponible`  | `bool`       | Indica si el producto está disponible.        |

Métodos principales: `cambiar_disponibilidad()`, `aplicar_descuento()`, `__str__()`.

### `Cliente` (modelos/cliente.py)
Representa a una persona registrada en el sistema del restaurante.

| Atributo               | Tipo de dato | Descripción                                  |
|------------------------|--------------|-----------------------------------------------|
| `nombre_completo`      | `str`        | Nombre completo del cliente.                  |
| `cedula`                | `str`        | Número de identificación del cliente.         |
| `telefono`              | `str`        | Número de contacto del cliente.               |
| `cliente_frecuente`     | `bool`       | Indica si el cliente es parte del programa de fidelidad. |
| `visitas_registradas`   | `int`        | Cantidad de visitas registradas del cliente.  |

Métodos principales: `registrar_visita()`, `__str__()`.

### `Restaurante` (servicios/restaurante.py)
Administra las listas de productos y clientes del sistema.

| Atributo     | Tipo de dato | Descripción                              |
|--------------|--------------|-------------------------------------------|
| `nombre`     | `str`        | Nombre comercial del restaurante.         |
| `direccion`  | `str`        | Dirección física del restaurante.         |
| `productos`  | `list`       | Lista de objetos `Producto` registrados.  |
| `clientes`   | `list`       | Lista de objetos `Cliente` registrados.   |

Métodos principales: `agregar_producto()`, `listar_productos()`,
`calcular_ingreso_potencial()`, `agregar_cliente()`, `listar_clientes()`,
`contar_clientes_frecuentes()`, `__str__()`.

## Ejecución del programa

Desde la carpeta `restaurante_app/`, ejecutar:

```bash
python3 main.py
```

El archivo `main.py` crea objetos de tipo `Producto` y `Cliente`, los agrega a un
objeto `Restaurante` y muestra en consola el menú, la lista de clientes, el ingreso
potencial por productos disponibles y la cantidad de clientes frecuentes.

## Reflexión sobre identificadores, tipos de datos y listas

Usar identificadores descriptivos (`agregar_producto`, `cliente_frecuente`,
`calcular_ingreso_potencial`) en lugar de nombres genéricos (`x`, `dato`, `metodo1`)
hace que el código se explique a sí mismo: cualquier persona que lo lea puede
entender qué hace cada clase, atributo o método sin necesidad de comentarios
adicionales. Esto facilita el mantenimiento y la colaboración en equipo.

Elegir el tipo de dato adecuado para cada atributo también es clave: usar `float`
para precios permite cálculos con decimales, `bool` para estados como
`disponible` o `cliente_frecuente` simplifica las condiciones lógicas, e `int`
para conteos como `visitas_registradas` evita errores de tipo. Finalmente, las
listas (`productos`, `clientes`) permiten que el servicio principal administre
una cantidad variable de objetos sin necesidad de crear una variable distinta
para cada uno, lo cual hace que el sistema sea escalable y fácil de extender.
