def run():
    """Executa este exercicio de forma isolada."""
    global a, b, c
    # questao 16
    a = int(input("Primeiro número: "))
    b = int(input("Segundo número: "))
    c = int(input("Terceiro número: "))

    # Comparações para ordenar
    if a <= b and a <= c:
        if b <= c:
            print(a, b, c)
        else:
            print(a, c, b)
    elif b <= a and b <= c:
        if a <= c:
            print(b, a, c)
        else:
            print(b, c, a)
    else:
        if a <= b:
            print(c, a, b)
        else:
            print(c, b, a)


if __name__ == "__main__":
    run()
