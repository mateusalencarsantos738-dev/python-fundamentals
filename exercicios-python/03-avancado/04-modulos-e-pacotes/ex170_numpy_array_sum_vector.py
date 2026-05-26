import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global matri, teste
    teste = np.array([12 , 3 , 4])
    matri = np.array([10 , 10 , 10])
    teste += matri

    print (teste)


if __name__ == "__main__":
    run()
