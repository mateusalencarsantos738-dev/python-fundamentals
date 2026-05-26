def run():
    """Executa este exercicio de forma isolada."""
    global palavra
    while True:
        palavra = input('Digite uma palavra: ').strip()
        if palavra == 'pare':
            print("Programa encerrado. Até mais!")
            break
        for letra in palavra:
            print(letra)


if __name__ == "__main__":
    run()
