class Produto:
    def __init__(self, nome , preço ):
        self.__nome = nome
        self.__preço = preço
             
    def get_nome(self): 
        return self.__nome

    def set_preço (self , novo_preço):
        if novo_preço > 0:
            self.__preço = novo_preço
        else:
            print ('Preço ivalido.')
            
    def ver_preço (self):
        return (self.__preço)


def run():
    global p

    p = Produto('Notebook' , 2000)
    print (p.get_nome())

    print (p.ver_preço())

    (p.set_preço(4000))
    print (p.ver_preço())


if __name__ == "__main__":
    run()
