'''
4. Nota de aprovação
Receba a nota de um aluno (0 a 10) e diga se ele foi aprovado (nota ≥ 6) ou reprovado.
'''

nota = float(input('Insira a sua nota: '))

if nota >= 0 and nota <= 10:
    if nota >= 6:
        print('Aprovado.')
    else:
        print('Reprovado.')
else:
    print('Nota inválida.')
    
    