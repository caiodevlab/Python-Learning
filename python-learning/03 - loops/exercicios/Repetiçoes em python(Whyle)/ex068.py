print('PAR OU IMPAR')
import random
nvitorias = 0
while True:
    compt = random.randint(1, 10)
    while True:
        try:
            nuser = int(input('Diga um valor: '))
            if 1 <= nuser <= 10:
                break
            print('Valor deve estar entre 1 e 10.')
        except ValueError:
            print('Digite um número inteiro válido.')
    euser = str(input('Par ou Impar? [P/I]: ')).upper()
    opera = (nuser + compt) % 2
    if euser not in ('P', 'I'):
        print('Opção inválida. Escolha P para Par ou I para Impar.')
        continue
    if (opera == 0 and euser == 'P') or (opera == 1 and euser == 'I'):
        print(f'Você jogou {nuser} e o computador {compt}. Total de {nuser + compt} DEU {"PAR" if opera == 0 else "ÍMPAR"}')
        print('Venceu\n Jogar novamente...')
        nvitorias += 1
    else:
        print('Você perdeu')
        print(f'Você venceu {nvitorias} vezes')
        break   