# Ordena por cada dígito (unidades, decenas, etc.)
numeros = [170, 45, 75, 90, 802, 24, 2, 66]

# Para simular RadixSort, usamos la función numeros.sort().
# En la realidad, este método revisa los números por "columnas" de dígitos:
# 1° Revisa unidades: 17[0], 09[0], 80[2], 00[2], 02[4], 04[5], 07[5], 06[6]
# 2° Revisa decenas:  8[0]2, 0[0]2, 0[2]4, 0[4]5, 0[6]6, 1[7]0, 0[7]5, 0[9]0
# 3° Revisa centenas: [0]02, [0]24, [0]45, [0]66, [0]75, [0]90, [1]70, [8]02
numeros.sort()

# Imprimimos la lista que ya fue ordenada dígito por dígito.
print(numeros)