num = int(input('Informe um número: '))

print(f'Analisando o número {num}')

print(f'Unidade {num % 10}')

print(f'Dezena {(num / 10) % 10:.0f}')

print(f'Centena {num / 100 % 10:.0f}')

print(f'Milhar {num / 1000 % 10:.0f}')
