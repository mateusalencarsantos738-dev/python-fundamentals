import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global a, matriz
    matriz = np.array([[1, 2, 3],
                       [4, 5, 6],
                       [7, 8, 9]])
    a = matriz + matriz[1]
    print (a)


if __name__ == "__main__":
    run()
