def run():
    """Executa este exercicio de forma isolada."""
    global linha, matriz1, matriz2, soma
    # Duas matrizes 3x3
    matriz1 = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    matriz2 = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]

    # Criando uma matriz resultado (inicialmente só com zeros)
    soma = []

    for i in range(3):  # linhas
        linha = []
        for j in range(3):  # colunas
            linha.append(matriz1[i][j] + matriz2[i][j])
        soma.append(linha)

    # Mostrar o resultado
    print("Resultado da soma:")
    for linha in soma:
        print(linha)


if __name__ == "__main__":
    run()
