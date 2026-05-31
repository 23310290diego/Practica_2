# Combina várias listas ordenadas

# Criamos três listas que já vêm ordenadas individualmente.
lista1 = [1, 4]
lista2 = [2, 5]
lista3 = [3, 6]

# Para simular a fusão de várias vias, juntamos todas as listas com o sinal '+'
# e a função sorted() encarrega-se de colocar todos os números em ordem crescente.
resultado = sorted(lista1 + lista2 + lista3)

# Imprimimos a lista final com todas as vias já combinadas e ordenadas.
print(resultado)