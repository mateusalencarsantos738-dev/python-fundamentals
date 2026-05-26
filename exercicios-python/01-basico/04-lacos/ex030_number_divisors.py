def run():
    """Executa este exercicio de forma isolada."""
    global numero
    numero = int(input("Digite um número: "))
    for i in range(1, numero  +1):
        if numero % i == 0:
            print (i)


if __name__ == "__main__":
    run()
