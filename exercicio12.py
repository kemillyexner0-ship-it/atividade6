ano_nascimento = int(input("Digite o ano de nascimento: "))
ano_atual = 2026
 
idade = ano_atual - ano_nascimento
 
print("Idade:", idade)
 
if idade >= 16:
    print("Pode votar")
else:
    print("Não pode votar")
 