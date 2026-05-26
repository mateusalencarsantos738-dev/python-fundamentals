def run():
    """Executa este exercicio de forma isolada."""
    global idade, nome, tupla_usuario
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    tupla_usuario = (nome, idade)

    print("Tupla criada:", tupla_usuario)


if __name__ == "__main__":
    run()
