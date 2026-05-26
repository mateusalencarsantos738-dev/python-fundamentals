def teste(n):
    teste = []
    dicionario = {}
    for i in n:   
        if  i  not in teste:
            print (i)
            teste.append(i)
            dicionario[i] = n.count(i)    
    return dicionario
lista = [ 'ded' , 'erfef' ,'fre'  ,'rfef' ,  'ded' , 'ded' , 'd' , 'd']


def run():
    # questao 6 

    print ( teste(lista))


if __name__ == "__main__":
    run()
