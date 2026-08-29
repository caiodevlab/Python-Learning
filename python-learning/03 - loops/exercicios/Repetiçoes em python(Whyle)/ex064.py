num = int(input('Digite um numero 999/para parar: '))
soma = 0
cont = 0
while num != 999:
    soma += num
    cont += 1
    num = int(input('Digite um numero 999/para parar: '))
print(f'Voce digitou {cont} numeros e a soma entre eles foi {soma}')