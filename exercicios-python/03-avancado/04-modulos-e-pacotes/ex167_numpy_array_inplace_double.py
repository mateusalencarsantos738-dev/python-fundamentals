import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global teste
    teste = np.array([12 , 3 , 4])
    teste += teste
    print (teste)


if __name__ == "__main__":
    run()
