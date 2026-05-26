def soma_natural(n):
    if n == 1:
        return 1 
    else:
        
        return n + soma_natural (n - 1)


def run():
    # questao 14 
    print (soma_natural(3))


if __name__ == "__main__":
    run()
