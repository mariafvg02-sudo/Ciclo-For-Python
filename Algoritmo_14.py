suma = 0#Variable para almacenar el valor de la suma, y esta inicializada en 0.
for i in range(5):#Recorremos el ciclo for 5 veces para solicitar al usuario que ingrese el numero.
    n = float(input("Ingrese su nota " ))#Le solicita al usuario que ingrese un número.
    suma = suma + n # Sumamos el número ingresado por el usuario a la variable suma, para ir acumulando el total.
promedio = suma / 5# Calculamos el promedio dividiendo la suma total entre la cantidad de números ingresados (5 en este caso).

if promedio > 3.0:# El condicional que evalua si la nota es mayor de 3, si si cumple es loógico que apruebe.
    print("Aprobastete con un promedio de:", promedio) # Muestra en consola el resultado del promedio de los números ingresados por el usuario, indicando que aprobaste.
else: # Si no se cumple con la condición, entonces repruba.
    print("Reprobaste con un promedio de:", promedio) # Muestra en consola el resultado del promedio de los números ingresados por el usuario, indicando que reprobaste.

