tempC= float(input('Informe a temperatura em ºC: '))
tempF= (9 * tempC )/5 + 32
tempK = tempC + 273
print('A temperatura de {:.2f} Celsius (°C), em Fahrenheit (°F) corresponde a {:.2f}°F e em Kelvin (K) corresponde a {:.2f}K'.format(tempC, tempF, tempK))