'''
6. Desconto em produto
Receba o valor de um produto e mostre o preço final com desconto de 10% se o valor for maior que 100; caso contrário, mostre o preço sem desconto.
'''

valor_produto = float(input('Insira o valor do produto: '))

if valor_produto > 100:
    print(f'O preço final com desconto é de {valor_produto*0.9:.2f}.')
else:
    print(f'O preço final do produto sem desconto é de {valor_produto:.2f}.')
    