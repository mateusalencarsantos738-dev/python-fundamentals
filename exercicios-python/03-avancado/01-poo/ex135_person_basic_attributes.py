class Pessoa:
    def __init__(self,nome, idade ):
        self.nome = nome
        self.idade = idade


def run():
    global p1

    p1 =  ( Pessoa('teus' , 25))

    print (p1.nome)
    print (p1.idade)


if __name__ == "__main__":
    run()
