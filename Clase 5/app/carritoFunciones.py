carrito = []

def agregarProducto(carrito, producto): 
    carrito.append(producto)
    return carrito

def quitarProducto(carrito,producto):
    carrito.remove(producto)
    return carrito

#carrito = agregarProducto(carrito, {"Nombre":"Mouse","Precio":2000})
#print(carrito)
#carrito = agregarProducto(carrito, {"Nombre":"Teclado","Precio":3000})
#print(carrito)