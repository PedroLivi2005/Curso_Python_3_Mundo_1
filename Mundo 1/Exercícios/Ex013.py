n1 = float(input('Qual é o salario do Funcionário? R$'))
au = n1 + (n1 * 15 / 100)
print('Um funcionário que ganhava R${:.2f}, com 15% de aumento, passa a receber R${:.2f}' .format(n1, au))
