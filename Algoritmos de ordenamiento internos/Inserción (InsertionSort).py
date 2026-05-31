# Creamos una lista desordenada con 4 números.
numeros = [5, 3, 8, 2]

# Recorremos la lista desde el segundo número (índice 1, que es el 3) hasta el final.
# El primer número (el 5) no se toca al inicio porque ya está en su lugar.
for i in range(1, len(numeros)):
    # Guardamos en 'actual' el número que queremos acomodar en esta vuelta.
    actual = numeros[i]
    
    # Ponemos una "marca" (j) justo en el número que está a la izquierda de 'i'.
    j = i - 1

    # Mientras no nos salgamos del inicio de la lista (j >= 0)
    # Y el número de la izquierda sea mayor que el que queremos acomodar (numeros[j] > actual)...
    while j >= 0 and numeros[j] > actual:
        # Movemos el número mayor un espacio hacia la derecha.
        numeros[j + 1] = numeros[j]
        
        # Retrocedemos la marca un lugar a la izquierda para seguir comparando.
        j -= 1

    # Cuando ya no hay números mayores a la izquierda, ponemos el número 
    # que guardamos en 'actual' en el espacio que quedó libre.
    numeros[j + 1] = actual

# Imprimimos la lista ya ordenada.
print(numeros)