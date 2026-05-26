def run():
    """Executa este exercicio de forma isolada."""
    global contador
    contador = 0
    while contador < 10:
        contador += 1
        if contador == 2 or contador == 5:
            print ('ignorar numero ')
            continue # pular o restante do laço
        print('Contador' , contador)


if __name__ == "__main__":
    run()
