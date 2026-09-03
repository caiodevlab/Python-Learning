pergunta = int(input('Quer ver a tabuada de qual valor ?: '))
cont = 0 

while pergunta > 0:
    cont += 1
    soma = pergunta * cont
    if cont > 10:
        break
    print(f'{pergunta} X {cont} = {soma}')
    if cont == 10:
        print('=' * 20)
        pergunta = int(input('Deseja ver a tabuada de qual outro valor?: '))
        print('=' * 20)
        cont = 0
print('Obrigadom, tenha um bom dia')
