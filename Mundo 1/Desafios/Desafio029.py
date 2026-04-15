km = int(input('Digite a velocidade do veículo: Km'))
if km > 80:
    multa = km - 80
    print(f'Você terá que pagar uma multa de R${multa * 7}')
else:
    print('O veículo está dentro do limite de velocidade.')
