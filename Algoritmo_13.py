n = int(input("Ingrese un número: ")) # Se solicita al usuario que ingrese un número, y que sea entero.
menor = n # Se asigna el valor del número ingresado por el usuario a la variable menor, para tener un punto de referencia para comparar los siguientes números ingresados por el usuario y encontrar el número menor entre ellos.

for i in range(9): # Ciclo que recorre los números del 1 al 10, para solicitar al usuario que ingrese un número.
    n = int(input("Ingrese un número: ")) #Le solcita al usuario qe iingrese un número.

    if n < menor: # Condicional if que evalua si el número ingresado por el usuario es menor que el número almacenado en la variable menor.
        menor = n # Si el número ingresado por el usuario es menor que el número almacenado en la variable menor, se asigna el valor del número ingresado a la variable menor, para actualizar el número menor encontrado hasta el momento.
print("El número menor es:", menor) # Muestra en consola el resultado del número menor ingresado por el usuario después de haber recorrido los 10 números solicitados.