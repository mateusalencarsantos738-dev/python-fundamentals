def run():
    """Executa este exercicio de forma isolada."""
    global lista, repetidos, teste
    # Ele olha se existem números repetidos.
    lista = []
    teste = 0
    repetidos = []
    while True:
        teste = int(input('Digite um número para lista, digite (0) para para terminar lista: '))
        if teste == 0 :
            break
        lista.append(teste)
    print ( lista)
    for i in lista:
        teste = i
        if lista.count(i) > 1 and i not in repetidos:
            repetidos.append(i)
    if len(repetidos) > 0:
        for i in repetidos:
            print (f'O {i} se repete {lista.count(i)} vezes.') 
    else:
        print ('Não tem números repetidos. ')


if __name__ == "__main__":
    run()
