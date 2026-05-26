def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor
    # 4. Escreva um algoritmo que analise uma lista e informe quantos elementos dessa lista são pares 
    teste = 0
    num = int(input('Quantos numeros terá para soma:'))
    lista = []
    lista_2 = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    for i in (lista):
        if i % 2 == 0:
            teste += 1
            lista_2.append (i)
        
    print (f'O total de nuemros que sao pares: {teste}, {lista_2}')
    print (lista)


if __name__ == "__main__":
    run()
