inventario = [
    [77012, "Mouse", 3, 10],
    [34442, "Teclado", 15, 10],
    [46597, "Monitor", 2, 5],
    [67798, "USB", 20, 10],
    [54469, "Audifonos", 1, 4]
]

def pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedir = stock_minimo - stock_actual
    else:
        pedir = 0

    return pedir


for articulo in inventario:

    nombre = articulo[1]
    stockA = articulo[2]
    stockM = articulo[3]

    pedir = pedido(stockA, stockM)

    print("Articulo:", nombre)
    print("Cantidad:", pedir)