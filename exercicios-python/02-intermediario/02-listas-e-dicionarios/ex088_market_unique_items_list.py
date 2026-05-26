def teste(n):
    
    lista_2 = []
    for i in n:
        if i not in lista_2:
            lista_2.append(i)
    
    return lista_2
mercado = ['goku' , 'goku' , 'teus' ]


def run():
    global lista
    #  questao 13

    teste(mercado)
    lista = teste(mercado)
    print (lista)


if __name__ == "__main__":
    run()
