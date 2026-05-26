class Conta_banco:
    def __init__(self, nome , saldo ):
        self.nome = nome
        self.__saldo = saldo

    def mostra_dados(self):
        return (f'{self.nome} e saldo: {self.__saldo:.2f}')

    def get_saldo(self):
        return self.__saldo

    def gasto(self, valor = 0 ):
        self.__saldo += valor
        
    def sacar_conta(self, valor = 0):
        self.__saldo -= valor

    def lucro(self):
        self.__saldo += self.__saldo * 0.10
        return self.__saldo
    def cu(self):
        print ()
class Conta_corrente(Conta_banco):
    def __init__(self, nome, saldo = 0):
        super().__init__(nome, saldo)

    def manutencao(self , valor):
        (self.gasto(valor))
        
    def depositar(self, valor = 0):
        if valor > 0:
            self.gasto(valor)
        else:
            print('Coloque dinheiro seu lixo.')

    def sacar(self, valor = 0):
        if self.get_saldo() > valor:
            self.sacar_conta(valor)
            print (f'valor sacado, R$-{valor}')
        else:
            print ('Dinheiro insuficinte.')
class Conta_poupanca(Conta_banco):
    
    def __init__(self, nome, saldo):
        super().__init__(nome, saldo)

    def rendimento(self):
        self.lucro()

    def depositar(self, valor = 0):
        if valor > 0:
            self.gasto(valor)
        else:
            print('Coloque dinheiro para depositar seu lixo.')

    def sacar(self, valor = 0):
        if self.get_saldo() > valor:
            self.sacar_conta(valor)
            print (f'valor sacado, R$-{valor}')
        else:
            print ('Dinheiro insuficinte.')


def run():
    global maria, teus
    # questao 11


       
            

    teus = Conta_corrente('mateus' , 10000.00)
    maria = Conta_poupanca('Maria', 100 )

    print (teus.mostra_dados())
    teus.manutencao(100)
    print (teus.mostra_dados())
    print (maria.mostra_dados())
    maria.rendimento()
    print (maria.mostra_dados())
    maria.depositar()
    print (maria.mostra_dados())
    teus.depositar()
    print (teus.mostra_dados())
    maria.sacar(2)
    teus.sacar(2022220)
    print (teus.mostra_dados())
    print (maria.mostra_dados())


if __name__ == "__main__":
    run()
