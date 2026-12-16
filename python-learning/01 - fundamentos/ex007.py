nome = str(input('Qual è seu nome?: '))
idade = int(input('Qual é sua idade?: '))
cidade = str(input('Qual é sua cidade?: '))

print('=' * 5, 'SEU PERFIL', '=' * 5)

print(f'Nome: {nome}\nIdade: {idade}\nCidade: {cidade}\nFaltam {18 - idade} anos para completar 18.')