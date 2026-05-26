def run():
    """Executa este exercicio de forma isolada."""
    global maior, maiores, matriz, teste
    #15
    matriz = [
        [2, 3, 4], 
        [3, 5, 9],
        [4, 4, 88]
    ]
    maior = 0
    maiores = []
    teste = 0
    for i in range(len(matriz) ):
        maior = matriz[i][0]
        for j in range(1,len(matriz[i])):
            if matriz[i][j] > maior:
                maior = matriz[i][j]
        maiores.append(maior)       
    print (maiores)


if __name__ == "__main__":
    run()
