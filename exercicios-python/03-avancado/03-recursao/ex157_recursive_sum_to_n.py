def soma(n):
    if n <= 1:
        return 1
    return n + soma(n - 1)


def run():
    # 14. Crie uma função recursiva que calcule a soma dos números de 1 até n.

    print (soma(1))


if __name__ == "__main__":
    run()
