def run():
    """Executa este exercicio de forma isolada."""
    global i, num
    #2 questao
    i = 0
    num = int(input('digite um numero para saber os pares:'))
    while i <= num:
        if i % 2 == 0:
            print (i)
        i += 1


if __name__ == "__main__":
    run()
