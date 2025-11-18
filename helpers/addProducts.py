# Crea la estructura a almacenar de los productos y devuelve un diccionario con la misma estructura
def addProduct(name, price, quantity):
    product = {
        'name':name,
        'price':price,
        'quantity':quantity,
        }
    return product