def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor, varialvel
    # 8. Escreva um algoritmo que verifique se uma lista está em ordem crescente.
    teste = True
    varialvel = 0

    num = int(input('Quantos números você quer inserir na lista? '))
    lista = []
    lista_2 = []
    for i in range (num):
        valor = (input('insira:'))
        lista.append(valor)
    for i in range(len(lista) - 1):
        if lista[i] > lista[i + 1]:
            teste = False
            break
        
    if teste:
        print('Ele esta em ordem crecente.')
    else:
        print('Ele não esta em ordem crecente.')


if __name__ == "__main__":
    run()
