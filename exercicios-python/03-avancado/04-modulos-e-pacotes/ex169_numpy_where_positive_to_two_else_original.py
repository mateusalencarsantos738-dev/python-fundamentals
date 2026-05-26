import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global arrAleatoria, teste
    # np.where(condição, valor_se_verdadeiro, valor_se_falso)

    arrAleatoria = np.random.randn(4,4)
    arrAleatoria
    teste = np.where(arrAleatoria > 0 , 2 , arrAleatoria)
    print (teste)


if __name__ == "__main__":
    run()
