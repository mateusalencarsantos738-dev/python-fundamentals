def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor
    # 5. Escreva um algoritmo que imprima os elementos de uma lista na ordem inversa.
    teste = 0
    num = int(input('Quantos números você quer inserir na lista? '))
    lista = []
    lista_2 = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    lista_2 = lista
    lista_2.reverse()
    print (lista_2) 
    #obs: o .reverse() ele muda a lista. Ficando reversa a parti dali.


if __name__ == "__main__":
    run()
