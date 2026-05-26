dados = {}  # Dicionário inicial vazio
def adicionar_usuario(nome, idade):
    novo_id = f"user{len(dados) + 1}"  # Gera user1, user2, etc
    dados[novo_id] = {
        "nome": nome,
        "idade": idade
    }


def run():
    # Exemplo de uso
    adicionar_usuario("Mateus", 25)
    adicionar_usuario("Ana", 30)
    adicionar_usuario("Carlos", 22)

    # Mostrar todos os usuários cadastrados
    for chave, usuario in dados.items():
        print(f"{chave} -> Nome: {usuario['nome']} | Idade: {usuario['idade']}")


if __name__ == "__main__":
    run()
