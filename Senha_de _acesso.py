senha_correta = 'senha123'

while True:
    senha = input("Informe a senha correta: ")
    if senha == senha_correta:
        print("ACESSO LIBERADO")
        break
    else:
        print("Acesso negado")
