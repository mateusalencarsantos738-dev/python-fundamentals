def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, teste, valor
    # 5. Escreva um algoritmo que imprima os elementos de uma lista na ordem inversa.
    teste = 0
    num = int(input('Quantos numeros terá para soma:'))
    lista = []
    lista_2 = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    lista_2 = lista[::-1]
    print (lista_2)
    #obs: o [::-1] serve apenas naquela linha ele não muda a lista.


if __name__ == "__main__":
    run()
