print('TABUADA INTELIGENTE')

num = int(input('Digite um numero: '))
cont = 10
print('=' * 5, f'TABUADA DO {num}', '=' * 5)

for cont in range(1, cont + 1):
    print(f'{num} X {cont} = {num * cont}')
