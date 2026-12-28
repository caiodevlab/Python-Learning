print('REGISTROS')
print('S - Para sair')

maioridd = 0
homens = 0
mulherdmen = 0
while True:
    try:
        idade = int(input('Qual a idade?: '))
    except ValueError:
        sexo = str(input('Deseja uma condição de parada?: (S/N): ')).upper()
        if sexo == 'S':
            print('Godbye')
            print(f'{maioridd} Pessoas são maiores de idade\n{homens} Homens foram cadastrados\n{mulherdmen} Mulheres são de menor')
            break
        if sexo == 'N':
            print('ERROS ACONTECEM ;)')
            continue

    sexo = str(input('Qual sexo(M/F) S: ')).upper()
    if idade >= 18:
        maioridd += 1
    
    elif sexo == 'M':
        homens += 1

    elif sexo == 'F' and idade <= 18:
        mulherdmen += 1

    elif idade or sexo == 'S':
        print(f'{maioridd} Pessoas são maiores de idade\n{homens} Homens foram cadastrados\n{mulherdmen} Mulheres são de menor')
        break
    else:
        print('ERROR')