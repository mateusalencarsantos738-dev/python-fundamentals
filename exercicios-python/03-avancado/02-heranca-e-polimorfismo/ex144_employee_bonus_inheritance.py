class Funcionario:
    def __init__(self , nome , salario):
        self.nome = nome
        self.__salario = salario

    def get_dados(self):
        return (f'Nome:{self.nome}, salario:R${self.__salario:.2f}')

    def get_bonus(self):
        return self.__salario
class Gerente(Funcionario):
    def __init__(self, nome, salario, setor , bonus = 0):
        super().__init__(nome, salario)
        self.setor = setor
        self.bonus = bonus
    def get_dados(self):
        return f'{super().get_dados()}, Setor:{self.setor}'

    def set_bonus(self):
        teste = super().get_bonus() + self.bonus
        return f'Salario atual mais bonus: R${teste:.2f}'


def run():
    global juninho, mateus
    # Questão 4

    

    mateus = Gerente('mateus' , 15000 , 'dev' , )
    juninho = Funcionario('Juninho', 1300)

    print (mateus.get_dados())
    print (juninho.get_dados())
    print (mateus.set_bonus())


if __name__ == "__main__":
    run()
