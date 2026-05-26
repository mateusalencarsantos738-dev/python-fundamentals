class Aluno:
    def __init__(self , nome , nota_1 , nota_2):
        self.nome = nome
        self.nota_1 = nota_1
        self.nota_2 = nota_2

    def media(self , frase ):
        media = (f'{(self.nota_1 + self.nota_2 )/ 2}, {frase}') 
        return media


def run():
    global mateus
    # Questão 1
    mateus = Aluno('Mateus' , 8 , 9)
    print (mateus.nome)
    print (mateus.nota_1)
    print (mateus.nota_2)
    print (mateus.media('Parebens.'))


if __name__ == "__main__":
    run()
