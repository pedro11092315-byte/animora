

for i in range(3):
    entrada = input('numero: ')

    if entrada.isnumeric():
        num1 = entrada
        break
        
    print('\ntente novamente')

print(f'\n\nnumero: {num1}')