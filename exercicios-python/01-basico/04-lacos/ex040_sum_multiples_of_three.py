def run():
    """Executa este exercicio de forma isolada."""
    global num, valor
    #10 questao
    num = int(input('coloque um valor:'))
    valor = 0 
    for i in range(0, num + 1):
        if i % 3 == 0:
            print (i)


if __name__ == "__main__":
    run()
