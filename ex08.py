'''
8. Par ou múltiplo de 5
Solicite um número inteiro e verifique:

Se ele é par, escreva “Par”.

Senão, se for múltiplo de 5, escreva “Múltiplo de 5”.

Caso contrário, escreva “Outro número”.
'''

numero_inteiro = int(input('Insira um número inteiro: '))

if numero_inteiro % 2 == 0:
    print('O número é par.')

elif numero_inteiro % 5 == 0:
    print('O número é múltiplo de 5.')

else:
    print('Outro número.')