def run():
    """Executa este exercicio de forma isolada."""
    global maior, tupla
    tupla = (1, 3 , 4 , 6)
    maior = tupla[0]
    for  valor in tupla:
        if valor > maior: 
            maior = valor 
    print (f'Maior valor, {maior}')
    #tuplas nao podem ser modificada


if __name__ == "__main__":
    run()
