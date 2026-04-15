frase = str(input('Digite uma frase: '))
fraselow = frase.lower()
print(f'A letra "a" aparece {fraselow.count("a")}')

print(f'A letra "a" aparece pela primeira vez na posição {fraselow.find('a')}')

print(f'A letra "a" aparece pela última vez na posição: {fraselow.rfind("a")}')
