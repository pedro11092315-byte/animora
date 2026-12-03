print('ola seja bem vindo ao caixa')
nome = input('qual o seu nome? ')
n = int(input('quantos produtos voce deseja?'))

preco_total = 0

for i in range(n):
    preco = float(input(f'Qual o preço do produto {i+1}? '))
    qtd = int(input(f'qual a quantidade do produto {i+1}? '))

    preco_total += preco * qtd

    desc = 0

    if preco_total >= 200:
        desc = 0.1

    elif preco_total >= 100:
        desc = 0.05 

valor_final = preco_total - (preco_total * desc)



print(f'cliente: {nome}')
