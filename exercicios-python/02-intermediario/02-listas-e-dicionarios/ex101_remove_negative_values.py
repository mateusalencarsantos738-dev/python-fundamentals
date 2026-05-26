def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor
    # 6. Escreva um algoritmo que remova todos os elementos nega vos de uma lista.
    teste = 0
    num = int(input('Quantos números você quer inserir na lista? '))
    lista = []
    lista_2 = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    for i in lista:
        if i > 0:
            lista_2.append (i)
    print (lista_2)


if __name__ == "__main__":
    run()
