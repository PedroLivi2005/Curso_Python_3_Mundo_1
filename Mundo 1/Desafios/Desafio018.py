import math
angulo = float(input("Digite o ângulo em graus: "))
# Convertendo graus para radianos
rad = math.radians(angulo)
seno = math.sin(rad)
cosseno = math.cos(rad)
tangente = math.tan(rad)
print(f'Para o ângulo de {angulo}°:')
print(f'O seno é {seno:.2f}')
print(f'O cosseno é {cosseno:.2f}')
print(f'A tangente é {tangente:.2f}')

'''
print('O ângulo de {} tem o SENO de {:.2f}' .format(ângulo, sin(radians(ângulo))))
print('O ângulo {} tem o COSSENO de {:.2f}' .format(ângulo, cos(radians(ângulo))))
print('O ângulo de {} tem o TANGENTE de {:.2f}' .format(ângulo, tan(radians(ângulo))))
'''