suma=0#Variable para almacenar el valor de la suma, y esta inicializada en 0.   
for i in range(5):#Recorremos el ciclo for 5 veces para solicitar al usuario que ingrese el numero.
    n = int(input("Ingrese un número: "))#Se solicita al usuario que ingrese un número, y se convierte a entero para poder realizar la suma.
    suma = suma + n # Sumamos el número ingresado por el usuario a la variable suma, para ir acumulando el total.
promedio = suma / 5 # Calculamos el promedio dividiendo la suma total entre la cantidad de números ingresados (5 en este caso).
print("El promedio de los números ingresados es:", promedio)# Muestra en consola el resultado del promedio de los números ingresados por el usuario.