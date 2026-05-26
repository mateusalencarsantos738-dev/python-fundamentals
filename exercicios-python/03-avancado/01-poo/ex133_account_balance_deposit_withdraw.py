class Saldo:
    def __init__(self, nome , saldo):
        self.nome = nome
        self.__saldo = saldo
    def get_ver_saldo(self):
        return(f'Saldo disponivel:R${self.__saldo:.2f}')

    def set_depositar(self , deposito):
        self.__saldo = self.__saldo + deposito
        return (f'Deposito efetuado com sucesso, disponivel agora:R${self.__saldo:.2f}')
    
    def set_sacar(self , sacar):
        if sacar > self.__saldo:
            
            return ('Saldo infuficinte.')
        else:
            self.__saldo = self.__saldo - sacar
            return f'Saque efetuado com sucesso, saldo disponivel agora apenas R${self.__saldo:.2f}'


def run():
    global mateus
    # Questão 3

    mateus = Saldo( 'Mateus' , 2000)
    print ( mateus.get_ver_saldo())
    print (mateus.set_depositar(290.85))
    print (mateus.set_sacar(298.30))


if __name__ == "__main__":
    run()
