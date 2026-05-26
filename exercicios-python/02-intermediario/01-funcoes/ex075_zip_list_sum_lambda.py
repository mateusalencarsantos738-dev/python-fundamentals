lista1 = [1, 2, 3]
lista2 = [4, 5, 6]


def run():
    global resultado, soma_dobrada

    soma_dobrada = lambda x, y: [i + j for i, j in zip(x, y)]
    resultado = soma_dobrada(lista1, lista2)
    print(resultado)


if __name__ == "__main__":
    run()
