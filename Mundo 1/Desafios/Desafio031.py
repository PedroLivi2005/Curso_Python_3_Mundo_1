n1 = int(input('Qual a distância da viagem? Km'))

if n1 <= 200:
    print(f'O valor a ser pago pela passagem é {n1 * 0.50}')
else:
    print(f'O valor a ser pago pela passagem é {n1 * 0.45}')
