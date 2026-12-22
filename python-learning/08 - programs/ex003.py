print('LISTA DE COMPRAS')
print('Fim faz o programa parar')
compras = []
i = 0
nprodutos = 0

while True:
    i += 1
    enter = str(input(f'Adicione o {i}° produto: ')).upper()

    if enter == 'FIM':
        break

    compras.append(enter)


print('=' * 5, 'LISTA DE COMPRAS', '=' * 5)
for i in range(len(compras)):

    print(compras[i])
    nprodutos += 1


print(f'Um total de {nprodutos} produtos foram cadastrados')

enter = str(input('Deseja remover algum produto?(S/N): ')).upper()

if enter == 'S':
    print('=' * 5, 'LISTA DE COMPRAS', '=' * 5)
    for i in range(len(compras)):
        print(compras[i])
        nprodutos += 1
    
    print('=' * 5,'Excluir produtos!','=' * 5)
    enter = str(input('Produto a excluir: ')).upper()
    if enter in compras:
        print('Produto encontrado chefe ;)')
        compras.remove(enter)

        print('=' * 5,'Nova Lista!','=' * 5)
        for i in range(len(compras)):
            print(compras[i])
            nprodutos += 1

    else:
        print('Produto não encontrado :(')

else:
    print('OBRIGADO, TENHA UM BOM DIA :)')