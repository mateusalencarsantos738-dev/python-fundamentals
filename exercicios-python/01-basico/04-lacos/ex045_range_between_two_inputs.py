def run():
    """Executa este exercicio de forma isolada."""
    global fim, inicio
    # atividade 15
    while True:
        inicio = int(input('Digite o inicio: '))
        fim = int(input('Digite o fim: '))
        if inicio > fim:
            for i in range (inicio , fim -1, -1):
                print (i)
        else:
            for i in range(inicio , fim +1):
                print (i)


if __name__ == "__main__":
    run()
