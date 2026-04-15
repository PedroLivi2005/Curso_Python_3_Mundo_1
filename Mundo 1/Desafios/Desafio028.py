import random
lista = [0, 1, 2, 3, 4, 5]

numero = random.choice(lista)

resposta = int(input('Tente adivinhar o que número estou pensando (entre 0 e 5): '))
if resposta == numero:
    print('Você acertou!')
else:
    print(f'Você errou!\n Resposta certa: {numero}')
