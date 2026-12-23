salario = float(input('Salário do funcionário: R$'))
salariofinal = salario + (salario * 15 /100)
print('Um funcionário que ganhava R${:.2f}, com um aumento de 15%, passou a receber {:.2f}'.format(salario, salariofinal))