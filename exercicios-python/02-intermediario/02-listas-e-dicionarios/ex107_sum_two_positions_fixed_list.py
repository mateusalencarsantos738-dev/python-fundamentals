def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, resultado, varialvel, verdadeiro, verificaçao, x, y
    # 9. Escreva um algoritmo que leia uma lista de 10 posições e em seguida ler também dois
    # valores X e Y quaisquer correspondentes a duas posições na lista. Ao final seu programa
    # deverá escrever a soma dos valores encontrados nas respec=vas posições X e Y.
    resultado = 0
    varialvel = 0
    verdadeiro = True
    lista = [1 , 2 , 2 , 4 , 5]
    lista_2 = []
    verificaçao = len(lista)

    while verdadeiro:
        while True:
            print (lista)
            print (f'Aviso selecione de 0 até {len(lista) - 1} para selciona o item x da lista! ')
            x = int(input('qual a posiçao de x:'))
            if x < verificaçao:
                print (f'Voçê selecionou {lista[x]}.')
                break
        while True:
            print (f'Aviso selecione de 0 até {len(lista) - 1} para selciona o item y da lista! ')
            y = int(input('qual a posiçao de y para soma com x:'))
            if y < verificaçao:
                verdadeiro = False
                print (f'Voçê selecionou {lista[y]}.')
                break
        
        resultado = lista[x] + lista[y]
        print (f'O soma da variante x e y deu {resultado}')
    print ('oi')


if __name__ == "__main__":
    run()
