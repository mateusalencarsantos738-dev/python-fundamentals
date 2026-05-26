def run():
    """Executa este exercicio de forma isolada."""
    global maior, matriz, x, y
    # 14. Leia uma matriz 3 x 3 e escreva a localização (linha e a coluna) do maior valor.
    matriz = [[2 , 3 , 4], 
              [3 , 5 , 9],
              [4 , 4 , 3]]
    maior = 0
    print (matriz)
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            print (matriz[i][j])
            if matriz[i][j] > maior:
                maior =  matriz[i][j]
                x = i
                y = j
    print ( f'O maior valor é {maior} e a posicção x:{x} e y:{y}.')
    print (matriz[1][2])


if __name__ == "__main__":
    run()
