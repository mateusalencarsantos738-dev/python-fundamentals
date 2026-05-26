from time import sleep


def run():
    """Executa este exercicio de forma isolada."""
    global lista, num, resultado, valor, verdadeiro, verificacao, x, y
    # 9. Escreva um algoritmo que leia uma lista de 10 posições e em seguida ler também dois
    # valores X e Y quaisquer correspondentes a duas posições na lista. Ao final seu programa
    # deverá escrever a soma dos valores encontrados nas respec=vas posições X e Y.


    resultado = 0
    verdadeiro = True
    num = int(input('Quantos itens você quer inserir na lista? '))
    lista = []

    for i in range(num):
        valor = int(input('Insira: '))
        lista.append(valor)

    verificacao = len(lista)

    while verdadeiro:
        while True:
            print(lista)
            print(f'Aviso: selecione de 0 até {len(lista) - 1} para selecionar o item X da lista!')
            x = int(input('Qual a posição de X: '))
            if 0 <= x < verificacao:
                print(f'Você selecionou {lista[x]}.')
                break

        while True:
            print(f'Aviso: selecione de 0 até {len(lista) - 1} para selecionar o item Y da lista!')
            y = int(input('Qual a posição de Y para somar com X: '))
            if 0 <= y < verificacao:
                verdadeiro = False
                print(f'Você selecionou {lista[y]}.')
                break

        resultado = lista[x] + lista[y]
        print(f'A soma dos valores nas posições X e Y é: {resultado}')

    # Efeito de encerramento com sleep
    print('Fim...')
    sleep(1)
    print('Fim..')
    sleep(1)
    print('Fim.')
    sleep(1)
    print('Fim')


if __name__ == "__main__":
    run()
