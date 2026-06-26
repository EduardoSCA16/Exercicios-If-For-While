# Bruno gerencia um pequeno comércio e quer saber qual produto teve o melhor 
# desempenho de vendas no mês passado. Ele registrou a quantidade vendida de 
# dois produtos: maçãs e bananas. Agora, ele precisa escrever um programa que
# identifique e exiba qual deles teve maior venda.

# Crie um programa que receba o número de vendas dos dois produtos e exiba uma 
# mensagem indicando qual deles vendeu mais. Se as quantidades forem iguais, 
# exiba uma mensagem dizendo que houve empate.

qnt_macas = int(input('Digite a quantidade de maçãs vendidas: '))
qnt_bananas = int(input('Digite a quantidade de bananas vendidas: '))

if qnt_macas > qnt_bananas:
    print('As maçãs tiveram mais vendas.')
elif qnt_bananas > qnt_macas:
    print('As bananas tiveram mais vendas.')
else:
    print('Ambas tiveram a mesma quantidade de vendas.')