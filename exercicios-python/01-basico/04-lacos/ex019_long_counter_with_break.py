def run():
    """Executa este exercicio de forma isolada."""
    global contador
    contador = -9999
    while True:
        print ('Contador:', contador)
        if contador == 3999:
            print ('Parando o laço com o break.')
            break # interromper laço.
        contador +=1


if __name__ == "__main__":
    run()
