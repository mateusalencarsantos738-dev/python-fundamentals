def saudaçao_personalizada(mensagem):
    def imprimi(nome):
        print(f'{mensagem}: {nome}!')
    return imprimi


def run():
    global oi
    oi = saudaçao_personalizada('oi')
    oi('Lucas')


if __name__ == "__main__":
    run()
