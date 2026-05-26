class Carro:
    def __init__ (self, marca , modelo):
        self.marca = marca
        self.modelo = modelo
        self._ligado = False

    def ligar(self):
        self._ligado = True
        print (f'{self.marca} {self.modelo} , Ligado')

    def desligar (self):
        self._ligado = False
        print (f'{self.marca} {self.modelo} , Desligado')

    def status(self):
        return 'Ligado' if self._ligado else 'Desligado'


def run():
    global meu_carro

    meu_carro = Carro('gtr34' , 'Nissa')
    meu_carro.ligar()
    print (meu_carro.status())
    meu_carro.desligar()


if __name__ == "__main__":
    run()
