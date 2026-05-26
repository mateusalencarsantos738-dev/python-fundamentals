class Conta:
    numero = 0
    def __init__(self, nome):
        self.nome = nome
        Conta.numero += 1 
        print (Conta.numero)

    def mostra_nome(self):
        return f'{self.nome} , número de contas: { Conta.numero}'


def run():
    global maria, teus
    # Questão 6

    

    teus = Conta('Mateus')
    maria = Conta ('Maria')

    print (teus.mostra_nome())


if __name__ == "__main__":
    run()
