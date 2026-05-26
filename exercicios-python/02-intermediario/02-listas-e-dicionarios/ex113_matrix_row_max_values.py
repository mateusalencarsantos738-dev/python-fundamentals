def run():
    """Executa este exercicio de forma isolada."""
    global maior, matriz, teste
    # 14. Leia uma matriz 3 x 3 e escreva a localização (linha e a coluna) do maior valor.
    matriz = [[2 , 3 , 4], 
              [3 , 5 , 9],
              [4 , 4 , 3]]
    maior = 0
    teste = []
    print (matriz)
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            print (matriz[i][j])
            if matriz[i][j] > maior and i == 0:
                maior =  matriz[i][j]
    teste.append(maior)
    maior = 0 
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            print (matriz[i][j])
            if matriz[i][j] > maior and i == 1:
                maior =  matriz[i][j]
    teste.append(maior)
    maior = 0 
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            print (matriz[i][j])
            if matriz[i][j] > maior and i == 2:
                maior =  matriz[i][j]
    teste.append(maior)
    print ( f'O maior valor é {teste} e a posicção x:.')


if __name__ == "__main__":
    run()
