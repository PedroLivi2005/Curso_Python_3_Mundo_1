a = float(input('Digite o 1° lado do triângulo: '))
b = float(input('Digite o 2° lado do triângulo: '))
c = float(input('Digite o 3° lado do triângulo: '))

if (a + b > c) and (a + c > b) and (b + c > a):
    print('Pode se formar um triângulo')
else:
    print('Não pode se formar um triângulo')
