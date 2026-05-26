import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global matriz, soma_colunas, soma_linhas
    # Criando a matriz 3x3
    matriz = np.array([[1, 2, 3],
                       [4, 5, 6],
                       [7, 8, 9]])

    print("Matriz 3x3:")
    print(matriz)

    # Soma de cada linha (axis=1)
    soma_linhas = np.sum(matriz, axis=1)
    print("\nSoma de cada linha:")
    print(soma_linhas)

    # Soma de cada coluna (axis=0)
    soma_colunas = np.sum(matriz, axis=0)
    print("\nSoma de cada coluna:")
    print(soma_colunas)


if __name__ == "__main__":
    run()
