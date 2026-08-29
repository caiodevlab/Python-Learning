termos = int(input('Digite quantos termos voce quer mostrar: '))

t1 = 1
t2 = 0
cont = 0
while cont < termos:
    soma = t1 + t2
    t1 = t2
    t2 = soma
    cont += 1
    print(soma, end=' -> ')
print('FIM')
