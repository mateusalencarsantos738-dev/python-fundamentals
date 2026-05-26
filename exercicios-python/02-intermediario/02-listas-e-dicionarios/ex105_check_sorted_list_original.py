def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor
    teste = 'Ele está em ordem crescente'

    num = int(input('Quantos números você quer inserir na lista? '))
    lista = []
    lista_2 = []

    for i in range(num):
        valor = int(input('Insira: '))
        lista.append(valor)
    lista_2 = lista[1:]
    print (lista[0])
    print (lista_2[1])


if __name__ == "__main__":
    run()
