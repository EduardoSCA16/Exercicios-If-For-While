# Você está recebendo uma lista de valores representando os produtos de sua 
# loja virtual e gostaria de calcular a soma total desses produtos para entender 
# o desempenho financeiro semanal.
# valores = [10, 20, 30, 40, 50]
# Crie um programa para implementar a soma.

import os
os.system('cls')

valores = [10, 20, 30, 40, 50]
valor_total = 0

for valor in valores:
    valor_total += valor

print(f'O valor total é de: R${valor_total}')