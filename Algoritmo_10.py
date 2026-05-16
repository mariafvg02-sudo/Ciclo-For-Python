contador = 0 #Variable para almacenar la cantidad los numeros pares ingresados, y esta inicializada en 0.
for i in range(5): #Recorremos el ciclo for 5 veces para solicitar al usuario que ingrese el numero
    n = int(input("Ingrese un número: ")) #Se solicita al usuario que ingrese un número. Debe ser numero entero.
    if n %2 == 0 : # Condicional que evalua que el numero ingresado por el usuario sea par.
        contador = contador + 1 # Si el numero ingresado es par, se suma 1 a la variable contador para ir acumulando la cantidad de números pares ingresados por el usuario.
print ("la cantidad de números pares es:", contador) # Muestra en consola la cantidad  de numeros pares ingresados por el usuario.