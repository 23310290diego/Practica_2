# Divide usando un pivote
def quicksort(lista):
    # Si la lista tiene 1 número o está vacía, ya está ordenada y la regresamos tal cual.
    if len(lista) <= 1:
        return lista

    # Elegimos el primer número de la lista como nuestro "pivote" (la referencia).
    pivote = lista[0]

    # Creamos una lista con todos los números que sean MENORES o iguales al pivote.
    menores = [x for x in lista[1:] if x <= pivote]
    
    # Creamos otra lista con todos los números que sean MAYORES al pivote.
    mayores = [x for x in lista[1:] if x > pivote]

    # Usamos la recursividad para ordenar la lista de menores y la de mayores,
    # y al final pegamos todo metiendo el pivote en medio.
    return quicksort(menores) + [pivote] + quicksort(mayores)

# Creamos una lista desordenada con 4 números.
numeros = [5, 3, 8, 2]

# Llamamos a la función e imprimimos el resultado ya ordenado.
print(quicksort(numeros))