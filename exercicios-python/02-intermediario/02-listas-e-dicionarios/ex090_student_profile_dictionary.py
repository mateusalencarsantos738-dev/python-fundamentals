aluno = {
    'nome': 'maria',
    'idade': '20',
    'curso': 'tecnico',
}


def run():
    print(aluno['nome'])  # maria
    print(aluno.get('curso', 'não encontrado'))  # tecnico


if __name__ == "__main__":
    run()
