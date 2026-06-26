# Uma professora precisa de um programa que ajude a calcular a média final dos 
# alunos e informe se foram aprovados, ficaram de recuperação ou reprovados. 
# As regras são:

# Média >= 7: Aprovado
# 5 <= Média < 7: Recuperação
# Média < 5: Reprovado
# Escreva um programa que receba três notas como entrada e calcule a média final. 
# Com base na média, exiba a situação do aluno.

import os
os.system('cls')

def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3

nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
nota3 = float(input('Digite a terceira nota: '))

media = calcular_media(nota1, nota2, nota3)

print(f'Média: {media:.2f}')
if media >= 7:
    print('Aprovado.')
elif 5 <= media <= 7:
    print('Recuperação.') 
else:
    print('Reprovado.')