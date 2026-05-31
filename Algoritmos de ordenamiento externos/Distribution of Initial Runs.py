# Divide los datos en bloques ordenados

# Creamos una lista desordenada con 6 números.
datos = [8, 3, 5, 1, 7, 2]

# Tomamos los primeros 3 números [8, 3, 5] y los ordenamos por separado.
bloque1 = sorted(datos[:3])

# Tomamos los últimos 3 números [1, 7, 2] y también los ordenamos por separado.
bloque2 = sorted(datos[3:])

# Imprimimos el primer bloque ya acomodado: [3, 5, 8]
print("Bloque 1:", bloque1)

# Imprimimos el segundo bloque ya acomodado: [1, 2, 7]
print("Bloque 2:", bloque2)