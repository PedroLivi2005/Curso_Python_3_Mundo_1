velocidade = int(input('Qual a velocidade atual do carro? Km'))
multa = velocidade - 80

if velocidade < 80:
    print('Tenha um bom dia, dirija com segurança!')
else:
    print(f'Multado, vovê excedeu o limite de 80Km \n Você devera pagar uma multa de R${7 * multa}')
    print('Tenha um bom dia, dirija com segurança!')
