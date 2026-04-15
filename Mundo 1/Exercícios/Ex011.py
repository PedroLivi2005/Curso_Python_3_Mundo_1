l = float(input('Largura da parede: '))
al = float(input('Altura da parede: '))

a = l * al
p = a / 2

print('Sua parede tem dimensão de {}x{} e sua área é de {}m².' .format(l, al, a))
print('Para pintar essa parede, você precisará de {:.4f}l de tinta.' .format(p))
