class Escola:
    def __init__(self, nome ):
        self._nome = nome
class Diciplina(Escola):
    notas = {}
    def __init__(self, nome, diciplinas=None  ):
        super().__init__(nome)
        Diciplina.notas[self._nome] = {}

    def adicionar_diciplina(self, teste):
        Diciplina.notas[self._nome][teste] =  []
        

    def mostrar_notas(self):
        d =  (Diciplina.notas )
        print (f'Diciplina:{d}')

    def adicionar_notas(self, disciplina, valor ):
        Diciplina.notas[self._nome][disciplina].append(valor)
 
    def media(self, diciplina):
        m = sum(Diciplina.notas[self._nome][diciplina]) / len(Diciplina.notas[self._nome][diciplina])
        print (m)


def run():
    global teus


    

    teus = Diciplina('Mateus')
    teus.mostrar_notas()

    teus.adicionar_diciplina('matematica')
    teus.mostrar_notas()
    teus.adicionar_diciplina('portugues')
    teus.mostrar_notas()
    teus.adicionar_notas('matematica' , 2)
    teus.mostrar_notas()
    teus.media('matematica')
    teus.adicionar_notas('matematica' , 5)
    teus.media('matematica')


if __name__ == "__main__":
    run()
