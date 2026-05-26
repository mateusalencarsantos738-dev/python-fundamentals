def teste(n):
    
    lista_2 = []
    for i in n:
        if i not in lista_2:
            lista_2.append(i)
    print (lista_2)
    return lista_2
mercado = ['goku' , 'goku' , 'teus' ]


def run():
    # quesato 13

    teste(mercado)


if __name__ == "__main__":
    run()
