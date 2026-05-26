class Forma:
    def desenha(self):
        print ('Desenhando uma forma')
class Circulo(Forma):
    def desenha(self):
        print ('Desenhando circulo')
class Quadrado(Forma):
    def desenha(self):
        print ('Desenhando quadrado')


def run():
    global formas




        

    formas =  [Circulo(), Quadrado(), Forma()]

    for forma in formas:
        forma.desenha()


if __name__ == "__main__":
    run()
