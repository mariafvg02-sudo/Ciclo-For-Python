contador= 0 #Variable para almacenar la cantidad de números positivos ingresados, y esta inicializada en 0.
for i in range(5): #Recorremos el ciclo for 5 veces para solicitar al usuario que ingrese el numero.
    n = int(input("Ingrese un número: ")) #Se solicita al usuario que ingrese un número. Debe ser numero entero.
    if n > 0 : # Condicional que evalua que el numero ingresado por el usuario sea positivo.
        contador = contador + 1 # Si el numero ingresado es positivo, se suma 1 a la variable contador para ir acumulando la cantidad de números positivos ingresados por el usuario.
print("La cantidad de números positivos ingresados es:", contador) # Muestra en consola el resultado de la cantidad de números positivos ingresados por el usuario.         
    
    