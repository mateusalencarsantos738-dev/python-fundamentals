class Conta:
    def __init__(self , nome , saldo):
        self.nome = nome
        self.__sando = saldo
    def get_saldo(self):
        return (self.__sando)


def run():
    global mateus
    # Questão 5 


    mateus = Conta('Mateus', 4000)
    print (mateus.get_saldo())


if __name__ == "__main__":
    run()
