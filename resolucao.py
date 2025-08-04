# Etapa 1: Cadastro
print("=== CADASTRO DE USUÁRIO ===")
usuario_cadastrado = input("Crie seu nome de usuário: ").strip()
senha_cadastrada = input("Crie sua senha: ").strip()
print("\nCadastro realizado com sucesso!\n")

# Etapa 2: Login
print("=== LOGIN ===")
tentativas = 0
limite = 3

while tentativas < limite:
    usuario_digitado = input("Digite seu nome de usuário: ").strip()
    senha_digitada = input("Digite sua senha: ").strip()

    if usuario_digitado == usuario_cadastrado and senha_digitada == senha_cadastrada:
        print(" Login realizado com sucesso! Acesso permitido.")
        break
    else:
        tentativas += 1
        print(" Usuário ou senha incorretos.")

        if tentativas < limite:
            print(f"Tentativas restantes: {limite - tentativas}\n")
        else:
            print(" Número máximo de tentativas atingido. Acesso bloqueado.")
