fatorial = int(input('digite o valor da operaçao: '))

res = 1

for i in range(1, fatorial+1):
    res *= i

print(res)