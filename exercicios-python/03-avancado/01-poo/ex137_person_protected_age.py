class Pessoa:
    def __init__(self,nome , idade ):
        self.nome = nome
        self._idade = idade
     
    def mostrar_idade(self): 
        return self._idade


def run():
    global p1


    p1 = Pessoa('Teus' , 19)

    print (p1._idade)

    print (p1.mostrar_idade())


if __name__ == "__main__":
    run()
