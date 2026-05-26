class Produtos:
    produtos = {}
    usuarios = 0
    def __init__(self, nome , preco):
        self.nome = nome 
        self.preco = preco
        Produtos.usuarios += 1
        Produtos.produtos[f'item{Produtos.usuarios} '] = self.preco
class Carrinho():
    def __init__(self):
        self.produtos = {}
   
    def adicionar_porduto(self,  produto):
        self.produtos[produto.nome] = produto.preco
        return f'{(self.produtos)}'

    def mostra_produtos (self):
        if len(self.produtos) == 0:
            print ('Não tem produtos no carrinho.')
            
        else:    
            print (self.produtos)       
            total_carrinho = 0
            for i , e in self.produtos.items():
                print (f'-{i}: R${e}')
                total_carrinho += e
            print (f'O valor total da compra R$:{total_carrinho:.2f}')


def run():
    global cafe, goku, motor, teste, tody


    cafe = Produtos('cafe' , 55.00)
    tody = Produtos ('tody' , 12.33)
    motor = Produtos ('motor' , 999.99)

    teste = Carrinho ()
    teste.adicionar_porduto(cafe)
    teste.adicionar_porduto(tody)
    teste.mostra_produtos()

    goku = Carrinho()
    goku.adicionar_porduto(cafe)

    goku.mostra_produtos()


if __name__ == "__main__":
    run()
