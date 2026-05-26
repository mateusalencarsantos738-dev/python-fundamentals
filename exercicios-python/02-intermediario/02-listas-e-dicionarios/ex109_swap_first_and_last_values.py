def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, valor, x
    # 10. Escreva um algoritmo que leia uma lista de 6 posições e troque os 3 primeiros valores
    # pelos 3 últmos. Escreva ao final a lista obtida.

    num = int(input('Quantos itens você quer inserir na lista? '))
    lista = []

    for i in range(num):
        valor = int(input('Insira: '))
        lista.append(valor)
    x = int(len(lista)) // 2
    print (lista)
    lista_2 = []
    lista_2 = lista[x:]
    print (lista_2)
    lista_2.extend(lista[:x])
    print (lista_2)
    print (x)


if __name__ == "__main__":
    run()
