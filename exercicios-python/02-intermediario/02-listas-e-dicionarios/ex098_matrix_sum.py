def run():
    """Executa este exercicio de forma isolada."""
    global matriz, soma
    matriz = [[1,2,3],
             [3,3,3], 
             [7,7,7], ]
    soma = 0
    for linha in matriz:
        for elemento in linha:
            soma += elemento
    print (soma)


if __name__ == "__main__":
    run()
