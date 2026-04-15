from random import shuffle
a1 = str(input('Primeiro aluno: '))
a2 = str(input('Segundo Aluno: '))
a3 = str(input('Terceiro aluno: '))
a4 = str(input('Quarto aluno: '))

a = [a1, a2, a3, a4]

shuffle(a)

print(f'A ordem de apresentação será \n {a}')
