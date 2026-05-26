class Pessoa:
    def __init__(self,nome ):
        self.nome = nome
     
    def falar(self, mensagem): 
        print (f'{self.nome} diz {mensagem}')


def run():
    global p1


    p1 = Pessoa('Teus')


    print (p1.nome)
    p1.falar("Oi, tudo bem?")


if __name__ == "__main__":
    run()
