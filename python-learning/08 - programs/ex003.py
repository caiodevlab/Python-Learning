print('LISTA DE COMPRAS')

compras = []
i = 0
nprodutos = 0

while True:
    i += 1
    enter = str(input(f'Adicione o {i}° produto: '))

    if enter == 'fim':
        break

    compras.append(enter)


print('=' * 5, 'LISTA DE COMPRAS', '=' * 5)
for i in range(len(compras)):

    print(compras[i])
    nprodutos += 1

print(f'Um total de {nprodutos} produtos foram cadastrados')
