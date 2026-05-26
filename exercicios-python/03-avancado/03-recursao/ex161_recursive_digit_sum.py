def teste(n):
    if n == 0:
        return 0
    else:
        return n % 10 + teste(n // 10)


def run():
    # 17. Crie uma função recursiva que receba um número inteiro positivo e 
    # retorne a soma de seus dígitos. Exemplo: soma_digitos(123) -> 6 (1 + 2 + 3) 

    
    print (teste(129))


if __name__ == "__main__":
    run()
