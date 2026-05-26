def aplicar(funnçao, valor):
    return funnçao(valor)
def triplo(x):
    return x * 3


def run():
    global result
    result  = aplicar(triplo , 4)
    print ( result)


if __name__ == "__main__":
    run()
