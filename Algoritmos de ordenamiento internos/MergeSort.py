# Divide la lista y luego la une ordenadamente
def mergesort(lista):
    # Si la lista tiene 1 número o está vacía, ya está ordenada y la regresamos.
    if len(lista) <= 1:
        return lista

    # Buscamos la posición de en medio de la lista para partirla en dos de forma exacta.
    mitad = len(lista) // 2

    # Usamos la recursividad para dividir la mitad izquierda hasta que queden números sueltos.
    izquierda = mergesort(lista[:mitad])
    
    # Hacemos lo mismo para dividir la mitad derecha.
    derecha = mergesort(lista[mitad:])

    # Aquí se simula la mezcla real: juntamos los dos pedazos (izquierda + derecha) 
    # y la función sorted() se encarga de acomodarlos en orden ascendente.
    return sorted(izquierda + derecha)

# Creamos una lista desordenada con 4 números.
numeros = [5, 3, 8, 2]

# Llamamos a la función e imprimimos el resultado ya ordenado.
print(mergesort(numeros))