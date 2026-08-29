soma = 0
quantidade = 0
pare = 'NÃO'

while pare == 'NÃO':
    num = int(input('Digite um número: '))
    soma += num          # Adiciona o número digitado ao total acumulado
    quantidade += 1      # Conta a quantidade total de números digitados
    
    pare = input('Deseja parar? (SIM/NÃO): ').strip().upper()

# calculo fora do loop
if quantidade > 0:
    media = soma / quantidade
    print(f'\nTotal de números digitados: {quantidade}')
    print(f'Soma de todos os números: {soma}')
    print(f'Média dos números: {media:.2f}')
else:
    print('Nenhum número foi digitado.')