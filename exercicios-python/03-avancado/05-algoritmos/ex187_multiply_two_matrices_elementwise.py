def run():
    """Executa este exercicio de forma isolada."""
    global matriz, matriz_21, matriz_result, soma
    # Quetão 4 
    matriz = [
        [6, 1, 8],
        [7, 5, 3]
        ]
    matriz_21 = [
        [6, 1, 8],
        [7, 5, 3]
        ]
    matriz_result = [[0 , 0 , 0],
                     [0 , 0 , 0]
                     ]
    soma = 0
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            soma = matriz[i][j]  * matriz_21[i][j]
            matriz_result[i][j] = soma
    print ( matriz_result)


if __name__ == "__main__":
    run()
