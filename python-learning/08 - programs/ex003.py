print('LISTA DE COMPRAS')
print('Fim faz o programa parar')
compras = []
i = 0
nprodutos = ''
while True:
    i += 1
    enter = str(input(f'Adicione o {i}° produto: ')).upper() .strip()

    if not enter .strip():
        print('Entrada Inválida')
        i -= 1
        continue
    elif enter in compras:
        print('Produto já cadastrado!')
        i -= 1
        continue

    elif enter == 'FIM':
        break

    compras.append(enter)


print('=' * 5, 'LISTA DE COMPRAS', '=' * 5)
for i in range(len(compras)):

    print(compras[i])
    nprodutos = len(compras)


print(f'Um total de {nprodutos} produtos foram cadastrados')
while True:
    enter = str(input('Deseja remover algum produto?(S/N): ')).upper()

    if enter == 'S':
        print('=' * 5, 'LISTA DE COMPRAS', '=' * 5)
        for i in range(len(compras)):
            print(compras[i])
        nprodutos = len(compras)
        print(f'{nprodutos} produto(s)')
        
    
        print('=' * 5,'Excluir produtos!','=' * 5)
        enter = str(input('Produto a excluir: ')).upper()
        
        if not enter .strip():
            print('Entrada vazia')
            enter = str(input('Produto a excluir: '))
        
        elif enter in compras:
            print('Produto encontrado chefe ;)')
            compras.remove(enter)

            print('=' * 5,'Nova Lista!','=' * 5)
            for i in range(len(compras)):
                print(compras[i])
            nprodutos = len(compras)
            print(f'Numero de produtos: {nprodutos}')
            enter = str(input('Remover mais algo? (S/N)')).upper()

            if enter == 'N':
                print('Obrigado e bom dia')
                break
            elif enter != 'N' and enter != 'S':
                print('Novamente')
                enter = str(input('Remover mais algo?: (S/N)')).upper()


        else:
            print('Produto não encontrado :(')

    else:
        print('OBRIGADO, TENHA UM BOM DIA :)')
        break