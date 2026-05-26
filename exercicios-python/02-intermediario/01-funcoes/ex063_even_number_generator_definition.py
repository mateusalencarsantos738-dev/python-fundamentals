def teste(n):
    for i in range(0, n +1 , 2):
        yield i


def run():
    # questao 8


    for i in teste(10):
    
        print (i)


if __name__ == "__main__":
    run()
