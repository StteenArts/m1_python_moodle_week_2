# Evalua la cantidada total de productos existentes
def quantityTotal(inventory):
    total = 0
    for i in inventory:
        total += i['quantity']
        
    return total