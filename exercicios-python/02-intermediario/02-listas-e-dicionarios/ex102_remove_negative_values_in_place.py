def run():
    """Executa este exercicio de forma isolada."""
    global lista, num, valor
    # 6. Escreva um algoritmo que remova todos os elementos nega vos de uma lista.
    lista = []

    num = int(input('Quantos números deseja inserir? '))

    for i in range(num):
        valor = int(input('Digite um número (positivo ou negativo): '))
        lista.append(valor)

    # Percorre uma cópia da lista
    for valor in lista[:]:
        if valor < 0:
            lista.remove(valor)  # Remove da lista original

    print('Lista sem os valores negativos:')
    print(lista)
    # O [:] serve para ele percore a lista interira sem erro. Poruqe acaba dando um certo erro sem isso, pois e ficaremovendo algo da lista enquanto ela esta sendo lida.


if __name__ == "__main__":
    run()
