class Retangulo:
    def __init__(self, altura, largura):
        self.__altura = altura
        self.base = largura

    def area(self):
        return (f'Área:{self.__altura * self.base} ')
    
    def perimetro(self):
        return (f'Perimetro:{2 * (self.base + self.__altura )}')


def run():
    global medida
    # Questão 2


    medida = Retangulo(5 , 8)

    print(medida.area())
    print (medida.perimetro())


if __name__ == "__main__":
    run()
