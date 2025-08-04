class Catalogo:
    def __init__(self, nome, peso):
        self.nome = nome
        self.peso = peso

    def apresentar(self):
        print(f"Nome: {self.nome}")
        print(f"Peso: {self.peso}")


class Animal(Catalogo):
    def __init__(self, nome, peso, bioma):
        super().__init__(nome, peso)
        self.bioma = bioma

    def apresentar(self):
        super().apresentar()
        print(f"Bioma: {self.bioma}")
        print("-----")


class Filhote(Catalogo):
    def __init__(self, nome, peso, sexo):
        super().__init__(nome, peso)
        self.sexo = sexo

    def apresentar(self):
        super().apresentar()
        print(f"Sexo: {self.sexo}")
        print("-----")


def cadastrar_animais():
    animais_catalogados = []

    while True:
        print("\n1 - Cadastrar animal adulto")
        print("2 - Cadastrar filhote")
        print("3 - Mostrar catálogo")
        print("4 - Sair")
        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            nome = input("Nome do animal: ")
            peso = input("Peso do animal: ")
            bioma = input("Bioma de origem: ")
            animal = Animal(nome, peso, bioma)
            animais_catalogados.append(animal)

        elif escolha == '2':
            nome = input("Nome do filhote: ")
            peso = input("Peso do filhote: ")
            sexo = input("Sexo do filhote: ")
            filhote = Filhote(nome, peso, sexo)
            animais_catalogados.append(filhote)

        elif escolha == '3':
            print("\n Catálogo de Animais:")
            for bicho in animais_catalogados:
                bicho.apresentar()

        elif escolha == '4':
            print("Encerrando sistema.")
            break

        else:
            print("Opção inválida. Tente novamente.")


# Iniciar sistema
cadastrar_animais() 



