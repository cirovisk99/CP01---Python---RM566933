'''
Calculadora simples

Receba dois números inteiros e uma operação (+, -, *, /) digitada pelo usuário. Use if-else para calcular e mostrar o resultado.
'''

primeiro_numero = float(input('Insira um número inteiro: '))
segundo_numero = float(input('Insira outro número inteiro: '))
operador = input('Insira o tipo de operação (+, -, *, /): ')

if operador == '+' :
    resultado = primeiro_numero + segundo_numero
    print(resultado)
elif operador == '-' :
    resultado = primeiro_numero - segundo_numero
    print(resultado)
elif operador == '*' :
    resultado = primeiro_numero * segundo_numero
    print(resultado)

elif operador == '/' :
    resultado = primeiro_numero / segundo_numero
    print(resultado)

else:
    print('Operador inválido.')
    