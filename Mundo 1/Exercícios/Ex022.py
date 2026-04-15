nome = str(input('Digite seu nome completo: '))
num_name = len(nome.replace(" ", ""))
first_name = nome.split()

print(f'Seu nome em maiúsculo é {nome.upper()}')

print(f'Seu nome em minúsculo é {nome.lower()}')

print(f'Seu nome tem ao todo {num_name} letras')
print(f'Seu nome tem ao todo {len(nome) - nome.count(" ")} letras')

print(f'Seu primeiro nome é {first_name[0]} e ele tem {len(first_name[0])} letras')
