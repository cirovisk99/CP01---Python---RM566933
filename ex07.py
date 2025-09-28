'''
7. Login simples
Peça um nome de usuário e uma senha. Se o usuário for "admin" e a senha "1234", exiba “Acesso permitido”; caso contrário, “Acesso negado”.
'''

nome_usuario = input('Insira o nome de usuário: ')
senha = input('Senha: ')

if nome_usuario == 'admin' and senha == '1234':
    print('Acesso permitido.')
    
#elif senha == '1234':
#    print('Senha já utilizada pelo usuário admin.')
    
else:
    print('Acesso negado.') 
    