def teste1(n):
    
    teste = []
    dicionario = {}
    for i in n:    
        if  i  not in teste:
            teste.append(i)
            dicionario[i] = n.count(i)    
    return dicionario
lista = [ 'ded' , 'erfef' ,'fre'  ,'rfef' ,  'ded' , 'ded' , 'd' , 'd' ,  'd' , 'd']
lista2 = [ 'maça' , 'agua' ,   'maça']


def run():
    print ( teste1(lista))
    print ( teste1(lista2))


if __name__ == "__main__":
    run()
