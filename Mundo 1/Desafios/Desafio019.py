import random
from typing import List

a1 = str(input('Digite o nome do 1° aluno: '))
a2 = str(input('Digite o nome do 2° aluno: '))
a3 = str(input('Digite o nome do 3° aluno: '))
a4 = str(input('Digite o nome do 4° aluno: '))

#a = [a1, a2, a3, a4]
a = [a1, a2, a3, a4]

print('O aluno sorteado é {}' .format(random.choice(a)))
