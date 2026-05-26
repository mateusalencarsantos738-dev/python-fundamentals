def run():
    """Executa este exercicio de forma isolada."""
    global matriz
    # quatsão 6
    matriz = [
        [6, 1, 8],
        [7, 5, 3],
        [2, 9, 4]]
        
    for i in range(len(matriz)):
        for j in range(len(matriz)):
            if matriz[i][j] % 2 == 0:
                matriz[i][j] = 0
    print (matriz)


if __name__ == "__main__":
    run()
