#Forma como string
n1 = str(input('Digite um número entre 0 e 9999: '))
print(f'Esse número tem unidade: {n1[3:]}')
print(f'Esse número tem dezena: {(n1[2::2])}')
print(f'Esse número tem centena: {(n1[1::3])}')
print(f'Esse número tem milhar: {(n1[0::4])}')
