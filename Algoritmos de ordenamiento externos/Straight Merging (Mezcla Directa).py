# Une dos listas ya ordenadas en una sola lista ordenada

# Creamos la primera lista que ya viene en orden (1, 4, 7).
lista1 = [1, 4, 7]

# Creamos la segunda lista que también ya viene en orden (2, 5, 8).
lista2 = [2, 5, 8]

# Para simular la fusión, juntamos ambas listas con el signo '+' (lista1 + lista2)
# y la función sorted() se encarga de acomodar todos los números en orden ascendente.
resultado = sorted(lista1 + lista2)

# Imprimimos la nueva lista combinada y perfectamente ordenada.
print(resultado)