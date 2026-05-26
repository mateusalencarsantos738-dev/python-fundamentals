class Animal:
    def __init__(self):
        self.__segredo = 'Oculto' # privado
class Mamifero (Animal):
    def mostra_segredo(self):
        print (self._Animal__segredo)


def run():
    global m


    m = Mamifero()
    m.mostra_segredo()


if __name__ == "__main__":
    run()
