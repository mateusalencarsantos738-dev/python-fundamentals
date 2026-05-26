def fatorial(n):
    print(n)
    if n == 5:
        return n
    else:
        return fatorial(n + 1)  # agora ele retorna o valor que vem da recursão


def run():
    print(fatorial(0))


if __name__ == "__main__":
    run()
