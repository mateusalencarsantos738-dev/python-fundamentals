def run():
    """Executa este exercicio de forma isolada."""
    global lista, lista_2, num, valor
    # atividade 2 Escreva um algoritmo que some os elementos de uma lista de números.
    valor = 0
    lista_2 = 0
    num = int(input('Quantos numeros tera para soma:'))
    lista = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    print (f'exibir lista1: {lista}')
    for i in (lista):
        lista_2 +=  (i)
    print (f'exibir lista2: {lista_2}')


if __name__ == "__main__":
    run()
