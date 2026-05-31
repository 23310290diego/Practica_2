# Simulación simple del resultado de varias fases de mezcla

# Creamos tres archivos temporales que ya contienen pequeños bloques ordenados.
# Nota que la distribución de los números varía en cada uno de ellos.
archivo1 = [1, 5]
archivo2 = [2, 6]
archivo3 = [3, 4]

# Para simular las fases de mezcla, juntamos todos los archivos con el signo '+'
# y la función sorted() se encarga de realizar la fusión final en orden ascendente.
resultado = sorted(archivo1 + archivo2 + archivo3)

# Imprimimos el resultado final con todas las fases de mezcla completadas.
print(resultado)