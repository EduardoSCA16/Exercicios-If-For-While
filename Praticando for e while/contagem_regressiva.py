# Aline está implementando uma funcionalidade que exibe mensagens personalizadas para os clientes durante uma promoção especial da sua nova loja de livros. O sistema deve exibir uma mensagem de contagem regressiva personalizada para cada número de 10 até 1, e ao final exibir a mensagem: "Aproveite a promoção agora!".

# Crie um programa que utilize um laço for para exibir as seguintes mensagens:

# Para números pares, exiba: "Faltam apenas <número> segundos - Não perca essa oportunidade!".
# Para números ímpares, exiba: "A contagem continua: <número> segundos restantes.".
# Ao final da contagem, exiba a mensagem: "Aproveite a promoção agora!".

import os
import time
os.system('cls')

def mensagem_par(segundo):
    print(f'Faltam apenas {segundo} segundos - Não perca essa oportunidade!')
    time.sleep(1)

def mensagem_impar(segundo):
    print(f'A contagem continua: {segundo} segundos restantes.')
    time.sleep(1)

for i in range(10, 0, -1):
    if i % 2 == 0:
        mensagem_par(i)
    else:
        mensagem_impar(i)
    
print('Aproveite a promoção agora!')