class Funcionario:
    def  __init__(self , nome , salario):
        self.nome = nome
        self.salario = salario
    def mostra_dados(self):
        return f'{self.nome}, salário: R${self.salario}'
class Gerente(Funcionario):
    def __init__(self, nome, salario , setor):
        super().__init__(nome, salario)
        self.setor = setor
    def mostra_dados(self):
        return super().mostra_dados() + f', setor: {self.setor}'


def run():
    global c

        

    c = Gerente ( 'teus' , 4000 , 'Bancario')
    print (c.mostra_dados())


if __name__ == "__main__":
    run()
