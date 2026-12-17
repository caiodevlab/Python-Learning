print('LISTA DE COMPRAS')

compras = []
i = 5
for i in range(1, i + 1):
    enter = str(input(f'Adicione o {i}° produto: '))
    compras.append(enter)

for i in range(len(compras)):
    print(compras[i])