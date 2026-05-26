def run():
    """Executa este exercicio de forma isolada."""
    global linhas
    # 19 atividade
    linhas = int(input('Quantas linhas de estrela:'))
    for i in range(linhas , 0 -1, -1):
        print ('x' * i)


if __name__ == "__main__":
    run()
