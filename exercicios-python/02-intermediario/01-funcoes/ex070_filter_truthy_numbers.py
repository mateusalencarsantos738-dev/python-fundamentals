numeros = [1 , 2 , 3 , 4 ]


def run():
    global dobros
    dobros = list(filter(lambda x:x * 2 , numeros)) # map
    print(dobros)


if __name__ == "__main__":
    run()
