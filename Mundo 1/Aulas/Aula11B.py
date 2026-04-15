print('\033[1;31;43mOlá, Mundo!\033[m')
print('\033[7mOlá, Mundo!\033[m')
a = 3
b = 5
nome = 'Pedro'
cores = {'limpa':'\033[m',
         'azul':'\033[34m',
         'amarelo':'\033[33m',
         'pretoebranco':'\033[7m'}
print(f'Os valores são \033[32m{a}\033[m e \033[31m{b}\033[m!!!')
print('Olá, Mundo prazer em te conhecer, {}{}{}!!!'.format(cores['amarelo'], nome, '\033[m'))
