n1 = str(input('Digite algo: '))
print('O tipo primitivo desse valor é {} \n' .format(type),
      'Só tem espaços? {} \n' .format(n1.isspace()),
      ' É um número? {} \n' .format(n1.isnumeric()),
      'É alfabético? {} \n' .format(n1.isalpha()),
      'É alfanumérico? {} \n' .format(n1.isalnum()),
      'Está em maiúsculas? {} \n' .format(n1.isupper()),
      'Está em minúsculas? {} \n' .format(n1.islower()),
      'Está capitalizada? {}' .format(n1.istitle()))
