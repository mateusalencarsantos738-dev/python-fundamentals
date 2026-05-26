def run():
    """Executa este exercicio de forma isolada."""
    global lista_2, matriz, teste, teste2, teste_3, v
    # faz o usuario cria as matrizes.
    matriz = []
    teste = int(input('quantas colunas vão ter na sua matriz: '))
    teste_3 = int(input('quantas linhas vão ter na sua matriz: '))
    lista_2 = []
    v = True
    while v:
        for i in range (teste):
            teste2 = int(input('Coloque o valor na lsita: '))
            lista_2.append(teste2)
            if len(lista_2) == teste:
                matriz.append(lista_2)
                lista_2 = []
        for i in ( matriz):
            print (i)
        if len(matriz) == teste_3:
            v = False
    print ('oi')


if __name__ == "__main__":
    run()
