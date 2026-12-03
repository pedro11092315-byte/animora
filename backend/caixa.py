total = 0

while True:
    valor = float(input("Digite o valor do produto (ou 0 para encerrar): R$ "))
    
    if valor == 0:
        break
        
    total += valor

print(f"\nTotal a pagar: R$ {total:.2f}")
