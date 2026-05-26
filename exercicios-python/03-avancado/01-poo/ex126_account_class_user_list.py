class Conta:
    lista = []
    def __init__(self, nome):
        self.__nome = nome
        Conta.lista.append(self.__nome) 
        
    def mostra_nome(self):
        return f'{self.__nome}'
    
    @classmethod
    def get_numero_de_contas(cls):
        return (f'Número de contas: {len(Conta.lista)}')

    @classmethod
    def get_usuarios(cls):
        for i in Conta.lista:
            yield i


def run():
    global maria, teus
    # questão 6

    
    

    teus = Conta('Mateus')
    maria = Conta ('Maria')

    print (teus.mostra_nome())
    print (Conta.get_numero_de_contas())

    for i in Conta.get_usuarios():
        print (i)


if __name__ == "__main__":
    run()
