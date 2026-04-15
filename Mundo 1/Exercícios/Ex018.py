from math import radians, sin, cos, tan
an = float(input('Digite o ângulo que você deseja: '))
sen = sin(radians(an))
coss = cos(radians(an))
tang = tan(radians(an))
print(f'O ângulo de {an} tem SENO de {sen:.2f}\nO ângulo de {an} tem COSSENO de {coss:.2f}\ne O ângulo de {an} tem TANGENTE de {tang:.2f}')
