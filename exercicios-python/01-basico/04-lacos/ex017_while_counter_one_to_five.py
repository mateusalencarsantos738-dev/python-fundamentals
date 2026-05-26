def run():
    """Executa este exercicio de forma isolada."""
    global contador
    contador = 1
    while contador <= 5:
        print (contador)
        contador += 1
    print ('end')


if __name__ == "__main__":
    run()
