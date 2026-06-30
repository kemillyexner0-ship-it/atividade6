senha_correta = "1234"
tentativas = 0
 
while tentativas < 3:
    senha = input("Digite a senha: ")
 
    if senha == senha_correta:
        print("Acesso permitido")
        break
 
    tentativas += 1
 
    if tentativas < 3:
        print("Senha incorreta. Tente novamente.")
 
if tentativas == 3:
    print("Acesso bloqueado.")
 