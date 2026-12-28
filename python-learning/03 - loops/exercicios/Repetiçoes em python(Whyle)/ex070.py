print('LOJA SUPER BARATAO')

compras = []
total = 0
produtos_maisdemil = 0

while True:
    produto = str(input('Nome do Produto: '))
    valor = float(input('Valor do Produto: '))
    compras.append([produto, valor])
    
    pergunta = str(input('Quer continuar? (S/N): ')).upper()

    if pergunta == 'S':
        continue
    
    elif pergunta == "N":
        menorvalor = compras[0][1]
        menorprodut = compras[0][0]

        print(5 * '=', 'FIM DO PROGRAMA', '=' * 5)
        
        for produto in compras:
            total = total + produto[1]
            if produto [1] < menorvalor:
                menorvalor = produto[1]
                menorprodut = produto[1]
            if produto [1] >= 1000:
                produtos_maisdemil += 1
        
        print(f'Total da compra {total}\nTotal de produtos +100R$ {produtos_maisdemil}\n Produto mais barato {menorprodut} {menorvalor}R$')

        break 
