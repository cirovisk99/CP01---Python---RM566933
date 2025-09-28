'''
1. Número positivo ou negativo
Peça ao usuário um número inteiro e verifique se ele é positivo, negativo ou zero.
'''

numero_inteiro = int(input('Insira um número inteiro: '))

if numero_inteiro > 0:
    print('O número é positivo.')
elif numero_inteiro < 0:
    print('O número é negativo.')
else:
    print('O número é igual a zero.')
    
    