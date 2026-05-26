def run():
    """Executa este exercicio de forma isolada."""
    global lista, resultado, teste, verdadeiro
    # 11. Leia uma lista de 5 posições e em seguida um valor X qualquer. Seu programa devera
    # fazer uma busca do valor de X no vetor lido e informar a posição em que foi encontrado
    # ou se não foi encontrado.
    teste = 'Ele não esta na lista.'
    resultado = int(input('Digite algo para saber se estar na lista: '))
    verdadeiro = True
    lista = [1 ,2 , 3 , 4 , 5, ]
    for i in lista:
        if resultado == i:
            teste = 'Ele está na lista.'
    print (teste)


if __name__ == "__main__":
    run()
