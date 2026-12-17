print('CAIXA ELETRONICO')

saldo = 1000

while True:

    pergunte = float(input('Quanto deseja sacar?: '))

    if pergunte <= 0:
        print('Valor inválido')

    elif pergunte > saldo:
        print('Saldo insuficiente')

    else:
        saldo -= pergunte
        print(f'Saque de {pergunte}R$ realizado com sucesso!\nSaldo atual na conta {saldo}')
        break
