nome = str(input('Nome do aluno: '))
nota1 = float(input('Primeira nota: '))
nota2 = float(input('Segunda nota: '))

situa = ''
media = (nota1 + nota2) / 2

if media >= 7:
    situa = 'Aprovado!'
elif media >= 5:
    situa = 'Recuperação'
else:
    situa = 'Reprovado'

print('=' * 5, 'RESULTADO', '=' * 5)
print(f'Aluno: {nome}\nMédia: {media}\nSituação: {situa}')