# Detecta secuencias ya ordenadas y las combina

# Creamos una lista que contiene dos bloques que ya vienen ordenados de fábrica:
# El primer bloque es [1, 3, 5] y el segundo bloque es [2, 4, 6].
datos = [1, 3, 5, 2, 4, 6]

# Para simular la combinación de estos bloques, usamos sorted().
# En la realidad, el programa busca dónde se rompe el orden para identificar 
# los bloques naturales y luego unirlos eficientemente.
resultado = sorted(datos)

# Imprimimos la lista final con las secuencias ya fusionadas y ordenadas.
print(resultado)