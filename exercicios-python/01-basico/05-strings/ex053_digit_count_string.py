def run():
    """Executa este exercicio de forma isolada."""
    global nome, total
    # 7 atividade 
    nome = (input('dogite um numero:'))
    total = len(nome)
    print(f'seu numero tem esse total de sigitos {total}')


if __name__ == "__main__":
    run()
