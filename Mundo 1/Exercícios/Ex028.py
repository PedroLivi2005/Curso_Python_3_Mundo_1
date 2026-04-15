from random import choice
print(18*'-=-' + '\nVou pensar em um número entre 0 e 5. Tente adivinhar...\n' + 18*'-=-')
num = int(input('Em que número eu pensei? '))

lista = [0, 1, 2, 3, 4, 5]
game = choice(lista)

if num == game:
    print('PARABÉNS! Você conseguiu me vencer!')
else:
    print(f'GANHEI! Eu pensei no número {game} e não no {num}!')

print(game)
