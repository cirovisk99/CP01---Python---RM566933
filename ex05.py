'''
5. Comparação de dois números
Peça dois números inteiros e informe qual deles é maior ou se são iguais.
'''

primeiro_numero = int(input('Insira um número inteiro: '))
segundo_numero = int(input('Insira outro número inteiro: '))


if primeiro_numero == segundo_numero:
    print('Os números são iguais.')
elif primeiro_numero > segundo_numero:
    print('O primeiro número é maior que o segundo número.')
else:
    print('O segundo número é maior que o primeiro número.')
    