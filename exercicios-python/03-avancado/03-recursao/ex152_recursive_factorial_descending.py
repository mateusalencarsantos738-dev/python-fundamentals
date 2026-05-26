def fatorial (n):
    if n == 1:
        return 1 # se coloca 2 retona duas vezes os resultados somado.
    else:
        return n * fatorial(n-1)


def run():
    print (fatorial(5))


if __name__ == "__main__":
    run()
