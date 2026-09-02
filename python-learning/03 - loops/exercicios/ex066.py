n = s = 0
ns = 0
while n != 999:
    n = int(input('Digite um numero: '))
    if n != 999:
        ns += 1
    if n == 999:
        break
    s += n

print(f'Voce digitou {ns} numeros e a soma entre eles foi {s}')

