contador = 0 # Variable que guarda el valor de la compra ye inicializa en 0.
for i in range(5): #El ciclo que recorre los números del 1 al 5 para pedirle el precio del producto al usuario.
    precio = float(input("Ingrese el precio del producto: ")) # Le pide al usuario que ingrese el precio del producto.
    contador = contador  + precio # Sumamos el precio ingresado por el usuario a la variable contador, para ir acumulando el total.

print("El total de su compra es:", contador) # Muestra en consola el total de la compra realizada por el usuario.