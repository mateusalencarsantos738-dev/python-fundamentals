class Animal:
    def __init__(self):
        self

    def falar(self):
        return 'Som genénerico'
class Cachorro(Animal):
    def falar(self):
        return 'Latido'
class Gato(Animal):
    def falae(self):
        return 'Miau'
def emitir_som (animal):
    print (animal.falar())


def run():
    emitir_som (Animal())
    emitir_som (Cachorro())


if __name__ == "__main__":
    run()
