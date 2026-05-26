class Conta:
    lista = {}
    def __init__(self, nome , idade):
        self.__nome = nome
        self.__idade = idade
        
        Conta.lista[nome] = self.__idade
        
    def mostra_nome(self):
        return f'{self.__nome}'
    
    @classmethod
    def get_numero_de_contas(cls):
        return (f'Número de contas: {len(Conta.lista)}')

    @classmethod
    def get_usuarios(cls):
        for i , e in Conta.lista.items():
            yield i , e


def run():
    global maria, teus
    # Questao 6

    
    

    teus = Conta('Mateus' , 24)
    maria = Conta ('Maria' , 23)

    print (teus.mostra_nome())
    print (Conta.get_numero_de_contas())

    for i , e in Conta.get_usuarios():
        print (f'Nome:{i}, idade:{e}')


if __name__ == "__main__":
    run()
