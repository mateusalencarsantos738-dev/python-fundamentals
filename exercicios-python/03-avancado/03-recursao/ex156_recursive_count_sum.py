def contar(n):
    if n == 1:
        return n
    else:
        
        
        return n + contar(n - 1)


def run():
    # questao 2
    


    print (contar(10))


if __name__ == "__main__":
    run()
