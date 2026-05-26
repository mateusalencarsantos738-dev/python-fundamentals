class Pagar:
    def pagar(self, valor = 'R$0.00'):
        print  (f'Escolha um metodo a ser pago.')
class Cartao:
    def pagar(self, valor = 'R$0,00'):
        print  (f'metodo de pagamento cartao, valor: R${(valor)}')
class Boleto:
    def pagar(self, valor = 'R$0,00'):
        print  (f'metodo de pagamento boleto, valor: R${(valor)}')
def processar(teste, valor = ''):
    teste.pagar(valor)


def run():
    global metodo
    # Quesão 8

    


    metodo = Cartao()

    processar(metodo , 22)


if __name__ == "__main__":
    run()
