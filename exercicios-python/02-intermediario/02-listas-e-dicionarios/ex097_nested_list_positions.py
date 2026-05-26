def run():
    """Executa este exercicio de forma isolada."""
    global lista
    lista = [[1,2,3], [3,3,3], [7,7,7], ]
    for i in range(len(lista)) :
        for  j in range(len(lista[i])):
            print (f'Elemento na posição [{i}][{j}] = {lista[i][j]}')


if __name__ == "__main__":
    run()
