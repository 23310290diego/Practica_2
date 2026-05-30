# Creamos una lista desordenada con 4 números.
numeros = [5, 3, 8, 2]

# Para simular un árbol, usamos la función sorted().
# En la realidad, esto toma cada número y lo acomoda en un "árbol" imaginario:
#      5
#    /   \
#   3     8
#  /
# 2
resultado = sorted(numeros)

# Imprimimos la lista que ya fue ordenada por el "árbol".
print(resultado)