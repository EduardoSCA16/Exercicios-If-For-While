# Lucas trabalha em TI e precisa garantir que a temperatura de uma 
# sala de servidores não ultrapasse 25°C. Ele quer um programa que 
# receba a temperatura atual como entrada e, se necessário, exiba 
# uma mensagem de alerta.

import os

def alerta():
    print('Alerta! Temperatura acima do limite permitido.')

os.system('cls')
temperatura = float(input('Digite a temperatura atual: '))

if temperatura > 25:
    alerta()
else:
    print('Temperatura estável.')