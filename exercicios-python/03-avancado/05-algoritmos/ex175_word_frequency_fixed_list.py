def teste():
    lista = [ 'ded' , 'erfef' ,'fre'  ,'rfef' ,  'ded' , 'ded' , 'd' , 'd']
    teste = []
    dicionario = {}
    for i in lista:    
        if  i  not in teste:
            teste.append(i)
            dicionario[i] = lista.count(i)    
    return dicionario


def run():
    print ( teste())


if __name__ == "__main__":
    run()
