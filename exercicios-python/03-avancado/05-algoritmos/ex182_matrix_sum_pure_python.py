def run():
    """Executa este exercicio de forma isolada."""
    global conta, lista, lista_2, lista_3, matriz, teste, teste_2
    lista = [[2 ,  2 ,  2], 
             [10 , 20 ,30],
             [1 ,  4  , 4]]

    lista_2 = [[2 ,  2 ,  2], 
               [10 , 20 ,30],
               [1 ,  4  , 4]]

    lista_3 = []
    conta = 0
    matriz = []
    for i in range(len(lista)):
        teste_2 = 0
        for j in range (len(lista[i])):
            teste = lista[i][j] + lista_2 [i][j]
        
            lista_3.append(teste)
            if len(lista_3) == 3:
                matriz.append(lista_3)
                lista_3 = []
            
    print (matriz)


if __name__ == "__main__":
    run()
