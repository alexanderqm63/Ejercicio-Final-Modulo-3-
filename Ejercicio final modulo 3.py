# ==========================
# DATOS INICIALES
# ==========================

videojuegos = {
    "VG001": {
        "nombre": "FIFA 26",
        "plataforma": "PlayStation 5",
        "precio": 250000,
        "cantidad": 10
    },
    "VG002": {
        "nombre": "Zelda: Breath of the Wild",
        "plataforma": "Nintendo Switch",
        "precio": 220000,
        "cantidad": 5
    },
    "VG003": {
        "nombre": "Forza Horizon 5",
        "plataforma": "Xbox Series X",
        "precio": 210000,
        "cantidad": 8
    }
}

# ==========================
# AGREGAR VIDEOJUEGO
# ==========================

def agregar_videojuego(videojuegos):

    codigo = input("Código: ")

    if codigo in videojuegos:
        print("Ese código ya existe.")
        return

    nombre = input("Nombre: ")
    plataforma = input("Plataforma: ")

    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))

    if precio <= 0:
        print("Precio inválido.")
        return

    if cantidad < 0:
        print("Cantidad inválida.")
        return

    videojuegos[codigo] = {
        "nombre": nombre,
        "plataforma": plataforma,
        "precio": precio,
        "cantidad": cantidad
    }

    print("Videojuego agregado correctamente.")

# ==========================
# MOSTRAR INVENTARIO
# ==========================

def mostrar_inventario(videojuegos):

    if len(videojuegos) == 0:
        print("No hay videojuegos registrados.")
        return

    print("\n===== INVENTARIO =====")

    for codigo in videojuegos:

        juego = videojuegos[codigo]

        print("Código:", codigo)
        print("Nombre:", juego["nombre"])
        print("Plataforma:", juego["plataforma"])
        print("Precio:", juego["precio"])
        print("Cantidad:", juego["cantidad"])
        print("----------------------")

# ==========================
# BUSCAR VIDEOJUEGO
# ==========================

def buscar_videojuego(videojuegos):

    codigo = input("Ingrese el código: ")

    if codigo in videojuegos:

        juego = videojuegos[codigo]

        print("\nVideojuego encontrado")
        print("Nombre:", juego["nombre"])
        print("Plataforma:", juego["plataforma"])
        print("Precio:", juego["precio"])
        print("Cantidad:", juego["cantidad"])

    else:
        print("Videojuego no encontrado.")

# ==========================
# ACTUALIZAR PRECIO
# ==========================

def actualizar_precio(videojuegos):

    codigo = input("Código del videojuego: ")

    if codigo not in videojuegos:
        print("No existe.")
        return

    nuevo_precio = float(input("Nuevo precio: "))

    if nuevo_precio <= 0:
        print("Precio inválido.")
        return

    videojuegos[codigo]["precio"] = nuevo_precio

    print("Precio actualizado.")

# ==========================
# REGISTRAR VENTA
# ==========================

def registrar_venta(videojuegos):

    codigo = input("Código del videojuego: ")

    if codigo not in videojuegos:
        print("Videojuego no encontrado.")
        return

    cantidad = int(input("Cantidad a vender: "))

    if cantidad <= 0:
        print("Cantidad inválida.")
        return

    if cantidad > videojuegos[codigo]["cantidad"]:
        print("No hay suficiente stock.")
        return

    videojuegos[codigo]["cantidad"] -= cantidad

    total = videojuegos[codigo]["precio"] * cantidad

    print("\n===== FACTURA =====")
    print("Juego:", videojuegos[codigo]["nombre"])
    print("Precio unitario:", videojuegos[codigo]["precio"])
    print("Cantidad:", cantidad)
    print("Total:", total)

# ==========================
# ESTADÍSTICAS
# ==========================

def mostrar_estadisticas(videojuegos):

    if len(videojuegos) == 0:
        print("No hay datos.")
        return

    total_juegos = len(videojuegos)

    valor_total = 0

    juego_costoso = ""
    precio_mayor = 0

    juego_stock = ""
    stock_mayor = 0

    suma_precios = 0

    for codigo in videojuegos:

        juego = videojuegos[codigo]

        valor_total += juego["precio"] * juego["cantidad"]

        suma_precios += juego["precio"]

        if juego["precio"] > precio_mayor:
            precio_mayor = juego["precio"]
            juego_costoso = juego["nombre"]

        if juego["cantidad"] > stock_mayor:
            stock_mayor = juego["cantidad"]
            juego_stock = juego["nombre"]

    promedio = suma_precios / total_juegos

    print("\n===== ESTADÍSTICAS =====")
    print("Total videojuegos:", total_juegos)
    print("Valor inventario:", valor_total)
    print("Más costoso:", juego_costoso)
    print("Mayor stock:", juego_stock)
    print("Promedio precios:", promedio)

# ==========================
# ELIMINAR VIDEOJUEGO
# ==========================

def eliminar_videojuego(videojuegos):

    codigo = input("Código a eliminar: ")

    if codigo in videojuegos:

        del videojuegos[codigo]

        print("Videojuego eliminado.")

    else:
        print("No existe.")

# ==========================
# MENÚ
# ==========================

def menu():

    while True:

        print("\n===== TIENDA DE VIDEOJUEGOS =====")
        print("1. Agregar videojuego")
        print("2. Mostrar inventario")
        print("3. Buscar videojuego")
        print("4. Actualizar precio")
        print("5. Registrar venta")
        print("6. Mostrar estadísticas")
        print("7. Eliminar videojuego")
        print("8. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_videojuego(videojuegos)

        elif opcion == "2":
            mostrar_inventario(videojuegos)

        elif opcion == "3":
            buscar_videojuego(videojuegos)

        elif opcion == "4":
            actualizar_precio(videojuegos)

        elif opcion == "5":
            registrar_venta(videojuegos)

        elif opcion == "6":
            mostrar_estadisticas(videojuegos)

        elif opcion == "7":
            eliminar_videojuego(videojuegos)

        elif opcion == "8":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")

# ==========================
# INICIO
# ==========================

menu()