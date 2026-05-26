class Animal:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        return 'Som genénerico'
class Cachorro(Animal):
    def falar(self):
        return 'Latido'


def run():
    global c


    c = Cachorro('Rex')
    print (c.falar())


if __name__ == "__main__":
    run()
