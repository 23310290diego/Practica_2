# Creamos una lista desordenada con 4 números.
numeros = [5, 3, 8, 2]

# Recorremos la lista posición por posición.
# La variable 'i' nos dice dónde debemos colocar el número más chico que encontremos.
for i in range(len(numeros)):
    # Al principio de cada vuelta, suponemos que el número actual es el más chico.
    menor = i

    # Buscamos en el resto de la lista (desde i + 1 hasta el final) 
    # para ver si hay un número todavía más pequeño.
    for j in range(i + 1, len(numeros)):
        # Si encontramos un número más chico que el que teníamos guardado...
        if numeros[j] < numeros[menor]:
            # Guardamos la posición de ese nuevo número más chico.
            menor = j

    # Intercambiamos los números: el más chico se va a la posición 'i'
    # y el que estaba en 'i' se mueve al lugar donde estaba el más chico.
    numeros[i], numeros[menor] = numeros[menor], numeros[i]

# Imprimimos la lista ya ordenada.
print(numeros)