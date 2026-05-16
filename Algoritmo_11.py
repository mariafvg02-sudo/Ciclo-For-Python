contador = 0 # Variable para almacenar la cantidad de números múltiplos de 3, y esta inicializada en 0.
for i in range(1,51): #Ciclo for que recorre los números del 1 al 50
    if i % 3 == 0:#Condicional if que evalua que el número actual del ciclo for sea múltiplo de 3, es decir, que al dividirlo entre 3 el residuo sea 0.
        contador = contador + 1 #Evalua si el número es múltiplo de 3, si es así, se suma 1 a la variable contador para ir acumulando la cantidad de números múltiplos de 3 encontrados en el rango del 1 al 50.
print("La cantidad de números múltiplos de 3 son :", contador) # Muestra en consola el resultado de la cantidad de números múltiplos de 3 encontrados en el rango del 1 al 50.