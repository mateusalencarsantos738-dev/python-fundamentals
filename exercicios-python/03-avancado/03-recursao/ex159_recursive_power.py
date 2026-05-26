def potencia(a, b):
    if b == 0:
        return 1
    else:
        
        return a * potencia(a, b - 1)


def run():
    # 15. Escreva uma função recursiva para calcular a^b (a elevado a b), onde b ≥ 0. 

    print (potencia( 2 , 3))


if __name__ == "__main__":
    run()
