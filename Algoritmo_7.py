suma = 0 #Variable para almacenar el valor de la suma, y esta inicializada en 0.
for i in range(5): #Recorremos el ciclo for 5 veces para solicitar al usuario que ingrese el numero.
    n=int(input("Ingrese un número: ")) #Se solicita al usuario que ingrese un número, y se convierte a entero para poder realizar la suma.
    suma = suma + n # Sumamos el número ingresado por el usuario a la variable suma, para ir acumulando el total.
print("La suma de los números ingresados es:", suma) # Muestra en consola el resultado de la suma total de los números ingresados por el usuario.1
