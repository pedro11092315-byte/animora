duplofatorial = int(input('digite o valor da operaçao: '))

res = 1

for i in range(duplofatorial, 0, -2):
    res *= i 
    print(f'res={res}\n\n')


print(res)
