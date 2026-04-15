n1 = float(input('Qual é o preço do produto? '))
d = n1 * 5 / 100
print('O produto que custava R${}, na promoção com desconto de 5% vai custar R${:.2f}' .format(n1, (n1 - d)))
