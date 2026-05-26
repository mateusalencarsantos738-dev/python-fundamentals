def teste(a , b):
    while b != 0:
        print ( a , b)
        a , b = b , a % b
    return a


def run():
    # questao 10 


    print (teste(5 , 10))


if __name__ == "__main__":
    run()
