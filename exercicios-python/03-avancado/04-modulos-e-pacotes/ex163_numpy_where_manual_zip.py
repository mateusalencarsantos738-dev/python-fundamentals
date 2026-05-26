import numpy as np


def run():
    """Executa este exercicio de forma isolada."""
    global cond, result, x_arr, y_arr
    x_arr = np.array([1.1 , 1.2 , 1.3 , 1.4 ,1.5])
    y_arr = np.array ([2.1 , 2.2 , 2.3 , 2.4 , 2.5])
    cond = np.array([True , False , True, False ])
    result = [(x if c else y)
    for x , y , c in  zip(x_arr, y_arr, cond)]
    result


if __name__ == "__main__":
    run()
