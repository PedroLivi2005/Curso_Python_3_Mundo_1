nome = str(input('Digite seu nome completo: '))
print(nome.upper())
print(nome.lower())
semespaco = len(nome.replace(" ", ""))
nomes = nome.split()
primeiro_nome = nomes[0]
print(semespaco, 'letras ao todo')
print(len(primeiro_nome), 'letras no primeiro nome')
