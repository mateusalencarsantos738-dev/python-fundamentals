class Conta:
    def __init__(self, saldo ):
        self.__saldo = saldo
             
    def ver_saldo(self): 
        return self.__saldo

    def depositar(self , valor):
        self.__saldo += valor


def run():
    global c

    c = Conta(999)
    print (c.ver_saldo())

    c.depositar(50)
    print(c.ver_saldo())

    print (c._Conta__saldo)

    print (c.__saldo)


if __name__ == "__main__":
    run()
