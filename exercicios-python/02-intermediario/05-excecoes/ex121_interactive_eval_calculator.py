def calculadora(n):
    print (eval(n))


def run():
    global teste
    # questao 12
    while True:
        teste = input('digite a conta:')
        calculadora(teste)


if __name__ == "__main__":
    run()
