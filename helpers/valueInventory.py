# Esta funcion nos evalua el total de los productos Individual
def totalInventory(product):
    total = 0
    total += product['price'] * product['quantity']

    return total

# Esta funcion evalua el valor total de todo el inventario
def inventoryTotals(inventory):
    sum = 0
    for i in inventory:
        sum += i['price'] * i['quantity']

    return sum