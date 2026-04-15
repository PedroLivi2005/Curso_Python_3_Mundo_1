salario = float(input('Qual o seu salário? R$'))

dez = salario * 10 / 100
quinze = salario * 15 / 100

if salario > 1200.50:
    print(f'Você terá um aumento de 10%, seu novo salário é {salario + dez}')
else:
    print(f'Você terá um aumento de 15%, seu novo salário é {salario + quinze}')
