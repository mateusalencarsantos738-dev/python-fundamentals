def primos(n):
    if n < 2:
        return False
    for i in range (2 , n // 2  +1):
        if n % i == 0:
            return False
    return True
def filt_primos(teste):
    return[n for n in teste if primos(n)]
lista = [ 1 , 3 , 7 , 10]


def run():
    # questao 1
    # def primos

    print (filt_primos(lista))
    for i in lista:
        if primos(i):
            print (i)


if __name__ == "__main__":
    run()
