def run():
    """Executa este exercicio de forma isolada."""
    global trupla_invertida, tupla
    tupla = (1, 3, 4, 5)
    trupla_invertida = ()

    for i in range(len(tupla) - 1, -1, -1):  # percorre de trás pra frente
        trupla_invertida += (tupla[i],)

    print("Original:", tupla)
    print("Invertida:", trupla_invertida)


if __name__ == "__main__":
    run()
