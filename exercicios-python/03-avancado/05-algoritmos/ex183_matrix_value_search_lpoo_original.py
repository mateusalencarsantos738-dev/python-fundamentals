def run():
    """Executa este exercicio de forma isolada."""
    global matriz, teste, verdade
    # O original procura em loop infinito; executa uma consulta.
    matriz = [[2, 2, 2], [10, 20, 30], [1, 4, 4]]
    verdade = ' Ele nâo está na lista.'
    teste = int(input('Qual valor deseseja verificar se está na lista: '))
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if teste == matriz[i][j]:
                verdade = 'Ele esta na lista'
    print(verdade)


if __name__ == "__main__":
    run()
