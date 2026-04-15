cidade = str(input('Digite o nome da sua cidade: ')).title()
cidadeverfic = cidade.split()
print(f'Verificação se o nome da cidade começa com "Santo": {'Santo' in cidadeverfic[0]}')
