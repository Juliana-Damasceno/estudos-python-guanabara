preco = float(input('Qual é o preço do produto? R$')) 
precofinal = preco - (0.05 * preco) 
print('O produto que custava R${}, na promoção com desconto de 5% vai custar R${:.2f}'.format(preco, precofinal))
