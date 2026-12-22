largura = float(input('Largura da parede: '))
altura = float(input('Altura da parede: '))
area = largura * altura
print('Sua parede tem dimensão {} x {} e a sua área é de {}m².'.format(largura, altura, area))

litros = area/2
print('Para pintar essa parede, você precisá de {} litros de tinta.'.format(litros))