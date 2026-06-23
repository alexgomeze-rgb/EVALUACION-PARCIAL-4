

def validar_nombre(nombre):
    if nombre.strip() == "":
        return False
    return True

def validar_stock(stock_str):
    if stock_str == "":
        return False
    for caracter in stock_str:
        if caracter < '0' or caracter > '9':
            return False
    return True

def validar_precio(precio_str):
    
    texto_limpio = precio_str.replace(".", "", 1)
    if texto_limpio == "" or not texto_limpio.isdigit():
        return False
    
    precio_num = float(precio_str)
    if precio_num > 0:
        return True
    return False


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar productos")
    print("6. Salir")
    print("=====================================")

def leer_opcion():
    opcion = input("Seleccione una opción (1-6): ")
    
    while opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5" and opcion != "6":
        print("Opción inválida. Intente nuevamente.")
        opcion = input("Seleccione una opción (1-6): ")
    return int(opcion)

def agregar_producto(lista_productos):
    print("\n--- Registrar Nuevo Producto ---")
    nombre = input("Nombre del producto: ")
    stock_raw = input("Stock inicial: ")
    precio_raw = input("Precio en pesos: ")

    if validar_nombre(nombre) == False:
        print("Error: El nombre no puede estar vacío.")
        return

    if validar_stock(stock_raw) == False:
        print("Error: El stock debe ser un número entero mayor o igual a cero.")
        return

    if validar_precio(precio_raw) == False:
        print("Error: El precio debe ser un número decimal mayor que cero.")
        return

    
    nuevo_prod = {}
    nuevo_prod["nombre"] = nombre.strip()
    nuevo_prod["stock"] = int(stock_raw)
    nuevo_prod["precio"] = float(precio_raw)
    nuevo_prod["disponible"] = False
    
    lista_productos.append(nuevo_prod)
    print("¡Producto agregado exitosamente!")

def buscar_producto(lista_productos, nombre_buscar):
    largo = len(lista_productos)
    for i in range(largo):
        producto_actual = lista_productos[i]
        if producto_actual["nombre"] == nombre_buscar:
            return i
    return -1

def eliminar_producto(lista_productos):
    print("\n--- Eliminar Producto ---")
    nombre = input("Ingrese el nombre del producto a eliminar: ")
    
    posicion = buscar_producto(lista_productos, nombre)
    
    if posicion != -1:
        lista_productos.pop(posicion)
        print("El producto ha sido eliminado.")
    else:
        print("El producto '" + nombre + "' no se encuentra registrado.")

def actualizar_disponibilidad(lista_productos):
    for prod in lista_productos:
        if prod["stock"] > 0:
            prod["disponible"] = True
        else:
            prod["disponible"] = False

def mostrar_productos(lista_productos):
    actualizar_disponibilidad(lista_productos)
    print("\n=== LISTA DE PRODUCTOS ===")
    
    if len(lista_productos) == 0:
        print("(No hay productos registrados aún)")
        return
        
    for prod in lista_productos:
        if prod["disponible"] == True:
            estado = "DISPONIBLE"
        else:
            estado = "SIN STOCK"
            
        print("Nombre:", prod["nombre"])
        print("Stock:", prod["stock"])
        print("Precio:", prod["precio"])
        print("Estado:", estado)
        print("********************************************")


productos = []
opcion_elegida = 0

while opcion_elegida != 6:
    mostrar_menu()
    opcion_elegida = leer_opcion()
    
    if opcion_elegida == 1:
        agregar_producto(productos)
        
    elif opcion_elegida == 2:
        print("\n--- Buscar Producto ---")
        nom = input("Ingrese el nombre a buscar: ")
        pos = buscar_producto(productos, nom)
        
        if pos != -1:
            p = productos[pos]
            print("\n[Producto Encontrado en posición", pos, "]")
            print("Nombre:", p["nombre"], "| Stock:", p["stock"], "| Precio:", p["precio"])
        else:
            print("Producto no encontrado.")
            
    elif opcion_elegida == 3:
        eliminar_producto(productos)
        
    elif opcion_elegida == 4:
        actualizar_disponibilidad(productos)
        print("\nDisponibilidad de productos actualizada con éxito.")
        
    elif opcion_elegida == 5:
        mostrar_productos(productos)
        
    elif opcion_elegida == 6:
        print("\nGracias por usar el sistema. Vuelva Pronto")