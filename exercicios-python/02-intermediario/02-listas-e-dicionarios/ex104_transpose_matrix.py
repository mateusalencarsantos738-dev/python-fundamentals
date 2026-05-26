def run():
    """Executa este exercicio de forma isolada."""
    global matriz, nova_linha, transporta
    matriz = [[1, 2, 3],
              [3, 3, 3],
              [7, 7, 7]]

    transporta = []

    # Transposição
    for j in range(len(matriz[0])):  # percorre colunas
        nova_linha = []
        for i in range(len(matriz)):  # percorre linhas
            nova_linha.append(matriz[i][j])
        transporta.append(nova_linha)

    print('Matriz Original:')
    for linha in matriz:
        print(linha)

    print('\nMatriz Transposta:')
    for linha in transporta:
        print(linha)


if __name__ == "__main__":
    run()
