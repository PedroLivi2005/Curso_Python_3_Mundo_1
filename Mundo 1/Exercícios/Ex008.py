n1 = float(input('Uma distância em metros: '))
print('A medida de {}m corresponde a' .format(n1),
      '\n{:.0f}km' .format(n1/1000),
      '\n{:.0f}hm' .format(n1/100),
      '\n{:.0f}dam' .format(n1/10),
      '\n{:.0f}dm' .format(n1*10),
      '\n{:.0f}cm' .format(n1*100),
      '\n{:.0f}mm' .format(n1*1000))
