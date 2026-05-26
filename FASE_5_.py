"""Problema 2: Se gestionan los precios de un menú de restaurante. El
menú se representa como una matriz: [Nombre del Producto, Categoría,
Precio Base].
Se requiere una funcionalidad para aplicar una promoción a productos
específicos.
Requisitos de Desarrollo
- Matriz: Crear una matriz con al menos 6 productos de diversas
categorías.
- Módulos: Se requiere un módulo (función) para calcular el precio
final de un producto.
- Lógica de Negocio:
✓ Aplicar un 15% de descuento si el producto cumple con la
categoría objetivo, específica y su precio base es mayor a
un umbral definido.
 Mantener el precio base si no se cumplen las condiciones.
- Salida: Mostrar cada producto, su precio base y el precio final con
la promoción aplicada"""

# ==============================
# MATRIZ DE PRODUCTOS
# [producto, Categoria, Precio Base]
# ==============================

# Definimos la estructura de datos principal como una lista de listas (matriz)
# Cada fila representa un producto: [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Comida", 18000],
    ["Pizza", "Comida", 25000],
    ["salchi-papa", "comida", 12000], # Las categorías se limpian luego para evitar errores
    ["Café", "Bebida", 5000],
    ["Gaseosa", "Bebida", 7000],
    ["jugo natural", "bebida", 8000],
    ["Helado", "postre", 10000],
    ["Torta", "Postre", 10000],
    ["miloja", "Postre", 10000] 
]

# ==============================
# FUNCION PARA GESTIONAR LA ORDEN DEL CLIENTE
# ==============================

def gestionar_orden_cliente(menu_items):
    """
    Controla el flujo de compra del cliente: muestra el menú, captura selecciones,
    identifica categorías únicas y calcula el descuento total.
    """
    orden_cliente = [] # Almacena los productos que el cliente va eligiendo
    # El set() es ideal aquí porque no permite duplicados automáticamente
    categorias_seleccionadas = set() 
    
    print("\n--- BIENVENIDO A NUESTRO RESTAURANTE ---")
    print("Seleccione los productos que desea comprar.")
    print("Para aplicar descuentos, intente seleccionar productos de diferentes categorías.")

    # Ciclo principal para que el usuario pueda agregar varios productos
    while True:
        print("\n--- MENÚ DISPONIBLE ---")
        # Recorremos la matriz para mostrar las opciones con un índice (1, 2, 3...)
        for i, producto in enumerate(menu_items):
            # Limpiamos espacios y ponemos mayúscula inicial para que se vea bien
            display_categoria = producto[1].strip().capitalize()
            print(f"{i+1}. {producto[0]} ({display_categoria}): ${producto[2]:,.0f}")
        print("-----------------------")
        print("Ingrese 'fin' para terminar su selección.")

        # Entrada de usuario: se limpia y se pasa a minúsculas para comparar con 'fin'
        seleccion = input("Ingrese el número del producto que desea añadir a su orden: ").lower().strip()
        
        if seleccion == 'fin':
            break
        
        try:
            # Intentamos convertir la entrada a un número entero
            idx = int(seleccion) - 1
            # Validamos que el número corresponda a una posición válida en la matriz
            if 0 <= idx < len(menu_items):
                producto_seleccionado = menu_items[idx]
                # Agregamos el producto a la lista de la compra
                orden_cliente.append(producto_seleccionado)
                # Agregamos la categoría al set. Si ya existe, el set no la duplica.
                categorias_seleccionadas.add(producto_seleccionado[1].strip().capitalize())
                print(f"'{producto_seleccionado[0]}' ha sido añadido a su orden.")
            else:
                print("Número de producto inválido. Por favor, ingrese un número del menú.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número o 'fin'.")
    
    # Verificamos si la lista tiene elementos antes de procesar cálculos
    if not orden_cliente:
        print("\nNo ha seleccionado ningún producto. ¡Esperamos verte pronto!")
        return

    # Determinar el porcentaje de descuento basado en la cantidad de categorías distintas
    num_categorias_distintas = len(categorias_seleccionadas)
    descuento_porcentaje = 0.0 # Valor inicial del descuento

    # Lógica de descuentos:
    # - 3 o más categorías -> 15% (0.15)
    # - Exactamente 2 categorías -> 10% (0.10)
    # - 1 categoría -> Sin descuento
    if num_categorias_distintas >= 3:
        descuento_porcentaje = 0.15 
        print(f"\n¡Felicidades! Ha seleccionado productos de {num_categorias_distintas} categorías distintas.")
        print("¡Obtiene un 15% de descuento en toda su orden!")
    elif num_categorias_distintas == 2:
        descuento_porcentaje = 0.10 
        print(f"\n¡Bien! Ha seleccionado productos de {num_categorias_distintas} categorías distintas.")
        print("¡Obtiene un 10% de descuento en toda su orden!")
    else: # num_categorias_distintas == 1
        print(f"\nHa seleccionado productos de {num_categorias_distintas} categoría. No aplica descuento por variedad de categorías.")

    # Mostrar el resumen de la orden con los precios finales
    print("\n--- RESUMEN DE SU ORDEN ---")
    total_base_orden = 0  # Sumatoria de precios sin descuento
    total_final_orden = 0 # Sumatoria de precios finales que pagará el cliente

    # Procesamos cada producto de la compra para el reporte final
    for item in orden_cliente:
        nombre, categoria, precio_base = item
        # El precio final individual depende del porcentaje calculado anteriormente
        precio_con_descuento = precio_base * (1 - descuento_porcentaje)
        
        print(f"Producto: {nombre} (Categoría: {categoria.strip().capitalize()})")
        print(f"  Precio Base: ${precio_base:,.0f}")
        if descuento_porcentaje > 0: # Si hay descuento, mostramos el detalle del mismo
            print(f"  Descuento Aplicado: {descuento_porcentaje*100:.0f}%")
            print(f"  Precio Final: ${precio_con_descuento:,.0f}")
        else:
            print(f"  Precio Final: ${precio_base:,.0f}")
        print("---------------------------")
        
        total_base_orden += precio_base # Sumamos al total acumulado original
        total_final_orden += precio_con_descuento
    
    # Resumen monetario final consolidado
    print(f"\nTOTAL BASE DE LA ORDEN: ${total_base_orden:,.0f}")
    print(f"TOTAL FINAL A PAGAR: ${total_final_orden:,.0f}")
    if descuento_porcentaje > 0: # Mostramos el ahorro total si el cliente calificó para descuento
        ahorro = total_base_orden - total_final_orden
        print(f"¡Su ahorro total es de: ${ahorro:,.0f}!")

# Ejecutar la función principal para gestionar la orden del cliente
gestionar_orden_cliente(menu)