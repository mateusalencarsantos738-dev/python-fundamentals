def teste(n):
    if n == 0:
        return 1
    else:
        print (n)
        return n + teste(n - 1)


def run():
    # 16. Crie uma função recursiva que imprima uma contagem regressiva de n até 1.
    
    
    teste(3)


if __name__ == "__main__":
    run()
