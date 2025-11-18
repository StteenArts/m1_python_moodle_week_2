# Importación de funciones desde módulos externos
# addProduct → crea un diccionario con los datos del producto
from helpers.addProducts import addProduct

# inventoryTotals → suma los valores totales de todos los productos del inventario
# totalInventory → calcula el valor total de UN producto (precio * cantidad)
from helpers.valueInventory import totalInventory, inventoryTotals

# quantityTotal → devuelve la suma de todas las cantidades de los productos
from helpers.quantityInventory import quantityTotal

# Control principal para mantener el programa ejecutándose
follow = True

# Lista donde se almacenarán los productos ingresados
inventory = []

# Ciclo principal
while follow:
    print('-----------------------------------------')
    print('')
    print('\033[95m  *** BIENVENIDO A TU CENTRO INTERACTIVO*** \033[0m')
    print('-----------------------------------------')
    # Opciones del menú principal
    print('\033[96m 1. Agregar Productos \033[0m')
    print('\033[94m 2. Mostrar Inventario \033[0m')
    print('\033[1m  3. Calcular Estadísticas \033[0m')
    print('-----------------------------------------')
    print('\033[91m 9. Salir del Sistema \033[0m')
    print('-----------------------------------------')
    print('')
    # Instanciamos un capturador de errores
    try:
        # Se solicita al usuario seleccionar una opción del menú
        option = int(input('Porfavor digite un número solamente: '))

        # -------------------------
        # OPCIÓN 1 — AGREGAR PRODUCTOS
        # -------------------------
        if(option == 1):
            # Iniciamos un ciclo 
            while True:
                # Instanciamos un capturador de errores
                try:
                    #Agregar los valores nombre, precio y cantidad en una lista
                    name = input('Ingrese el nombre del producto: ')
                    price = float(input('Ingrese el precio: '))
                    quantity = int(input('Ingrese la cantidad: '))

                    # Validación simple: precio y cantidad deben ser positivos
                    if(price > 0 and quantity > 0):

                        # Se agrega el producto usando la función importada
                        inventory.append(addProduct(name,price,quantity))
                        print('-----------------------------------------')
                        print(f'\033[92m Se agrego exitosamente el siguiente producto! \033[0m')
                        print('')
                        print('\033[94m ****************************************** \033[0m')
                        print(f'\033[1m Nombre: {name} \033[0m')
                        print(f'\033[1m Precio: {price} \033[0m')
                        print(f'\033[1m Cantidad: {quantity} \033[0m')
                        print('\033[94m ****************************************** \033[0m')
                        print('\n')
                        print('\033[1m ¿Desea Agregar un nuevo producto? \033[0m')

                        # Preguntamos si queremos agregar otro producto o volver al menu principal
                        add = input('Si = Agregar Otro | No = Volver al menú: ').lower()

                        # Validamos si repite el ciclo si no rompe el ciclo actual
                        if(add == "si"):
                            # Repite ciclo
                            continue
                        else:
                            # Rompe ciclo
                            break
                    # En caso de que ninguno cumpla devolvemos el valor error (ValueError)
                    else:
                        raise ValueError
                except ValueError:
                    print('\033[91m El valor debe ser un Entero.... LETRAS NO PERMITIDOS!  \033[0m')
                    continue

        # -------------------------
        # OPCIÓN 2 — MOSTRAR INVENTARIO
        # -------------------------        
        elif(option == 2):

            # Verifica si hay productos
            if(len(inventory) > 0):
                print('\n')
                print('\033[92m ********* INVENTARIO *************** \033[0m')
                print('\033[96m ******************************************** \033[0m')
                # Recorre e imprime cada producto almacenado
                for i in inventory:
                    print(f'\033[1m Producto: {i['name']} \033[0m')
                    print(f'\033[1m Precio: {i['price']} \033[0m')
                    print(f'\033[1m Cantidad: {i['quantity']} \033[0m')
                    print('\033[96m ***************************************** \033[0m')
                    continue
            else:
                # En caso de que el inventario este vacío
                print('*****************************************')
                print('\033[93m Aún no existe inventario \033[0m')
                print('*****************************************')
                continue

        # -------------------------
        # OPCIÓN 3 — ESTADÍSTICAS DEL INVENTARIO
        # -------------------------
        elif(option == 3):
            # Almacenamos un Boolean para manejar el ciclo
            on = True
            # Submenú de estadísticas
            while on:
                # Inicializamos un capturador de errores
                try:
                    # Submenu
                    print('********** Estadísticas ******************')
                    print('1. Valor total en inventario')
                    print('2. Cantidad total de productos agregados')
                    print('-----------------------------------------')
                    print('9. Volver al menú principal')
                    print('\n')

                    # Option del usuario
                    desicion = int(input('¿Que desea hacer?: '))

                    # Ver total del inventario
                    if(desicion == 1):
                        print('******** EN EL INVENTARIO ************')
                        print(f'El valor por cada producto es el siguiente: ')
                        print('\n')

                        # Imprime el valor de cada producto (precio * cantidad) 
                        for i in inventory:
                            print('')
                            print('*****************************************')
                            print(f'Para el producto: {i['name']}')
                            print(f'Contiene este valor en inventario: {totalInventory(i)}')
                            print('*****************************************')

                        # Valor total del inventario
                        print('-------------------------------------------------------------')
                        print(f'\033[95m El valor Total del Inventario es: {inventoryTotals(inventory)} \033[0m')
                        print('-------------------------------------------------------------')
                        print('\n')
                        
                    # ---- ESTADÍSTICA 2: cantidad total de unidades ----
                    elif(desicion == 2):
                            print('')
                            print('*****************************************')
                            print(f'\033[95m Existen: #{quantityTotal(inventory)} productos \033[0m')
                            print('*****************************************')
                            print('\n')
                            # Continuamos el ciclo
                            continue
                    # Salir al submenu
                    elif(desicion == 9):
                        on = False
                    else:
                        # En caso de que ningun valor se cumpla llamamos el error (ValueError)
                        raise ValueError
                except ValueError:
                    print('\n')
                    print('-----------------------------------------')
                    print('\033[93m Porfavor diligencie un valor valido  \033[0m')
                    print('-----------------------------------------')
                    print('\n')
                    # Repetimos el ciclo
                    continue
        # Salir al menu principal
        elif(option == 9):
            print('\033[91m Saliendo del Sistema! Hasta luego. \033[0m')
            print('-----------------------------------------')
            # Rompremos ciclo
            break
        else:
            # En caso de que no se reconozca ninguna opcion
            print('')
            print('-----------------------------------------')
            print('\033[93m Valor no valido intente nuevamente! \033[0m')
            # Repetimos el ciclo
            continue
    # Capturador de errores del menu principal
    except ValueError:
        print('')
        print('-----------------------------------------')
        print('\033[93m La entrada no puede ser texto. Intentente nuevamente! \033[0m')
        print('')
        # Repetimos el ciclo
        continue

""" 
    En este ejercicio se busca poder agregar de una forma comoda los productos y que el usuario pueda continuar sus operaciones y creaciones.

    Sin que el usuario salga del sistema por (error o por valores no permitidos) el cual repite los ciclos para que cumpla las espectativas del usuario.
    Mostrar el inventario sus productos cantidades y precios totales de inventario
    Y calcular estadisticas segun solicite el usuario
"""