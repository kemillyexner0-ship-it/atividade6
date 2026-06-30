salario = float(input("Digite o salário: R$ "))
 
if salario <= 2000:
    aumento = salario * 0.10
else:
    aumento = salario * 0.05
 
novo_salario = salario + aumento
 
print("Aumento: R$", aumento)
print("Novo salário: R$", novo_salario)
 