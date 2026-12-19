print('LISTA DE COMPRAS')

compras = []
i = 5
nprodutos = 0
for i in range(1, i + 1):
    enter = str(input(f'Adicione o {i}° produto: '))
    compras.append(enter)

for i in range(len(compras)):
    print(compras[i])
    nprodutos += 1

print(f'Um total de {nprodutos} produtos foram cadastrados')
