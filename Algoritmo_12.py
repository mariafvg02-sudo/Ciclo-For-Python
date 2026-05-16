contador= 0 #Variable para almacenar el número mayor ingresado por el usuario, y esta inicializada en 0.
for i in range (10): #El ciclo para recorrer los números del 1 al 10, para solicitar al usuario que ingrese un número.
    n = int(input("Ingrese un número: ")) #Se solicita al usuario que ingrese un número, y se convierte a entero para poder compararlo con el número mayor almacenado en la variable contador.
   
    if n > contador:#Condicional if que evalua si el número ingresado por el usuario es mayor que el número almacenado en la variable contador.
        contador = n # Si el número ingresado por el usuario es mayor que el número almacenado en la variable contador, se asigna el valor del número ingresado a la variable contador, para actualizar el número mayor encontrado hasta el momento.
print("El numero mayor es:", contador) # Muestra en consola el resultado del número mayor ingresado por el usuario después de haber recorrido los 10 números solicitados.