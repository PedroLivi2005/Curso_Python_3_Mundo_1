n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
n3 = int(input('Digite outro número: '))

if n1 - n2 > 0 and n1 - n3 > 0:
    print(f'{n1} é o maior número')
    if n3 < n2:
        print(f'{n3} é o número menor')
    elif n3 == n2:
        print(f'{n3} é o número menor')

elif n2 - n1 > 0 and n2 - n3 > 0:
    print(f'{n2} é o maior número')
    if n1 < n3:
        print(f'{n1} é o número menor')
    elif n3 == n1:
        print(f'{n3} é o número menor')

else:
    print(f'{n3} é o maior número')
    if n1 < n2:
        print(f'{n1} é o número menor')
    elif n1 == n2:
        print(f'{n1} é o número menor')
