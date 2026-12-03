import random

nomes = []

qtd = int(input("Quantas pessoas vão participar do sorteio? "))

for i in range(1, qtd + 1):
    nomes.append(input(f"Nome do {i}º participante: "))

vencedor = random.choice(nomes)
print(f"\nO vencedor foi: {vencedor}!")
