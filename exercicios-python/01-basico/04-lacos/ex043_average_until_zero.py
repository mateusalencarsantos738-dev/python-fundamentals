def run():
    """Executa este exercicio de forma isolada."""
    global divisores, num, numeros, soma, verdade
    #13 questao
    soma = 0
    num = 0
    divisores = 0
    verdade = True
    while verdade:
        numeros = int(input('(digite: -100, para sair) digite numeros para descobrir a media: '))
        if numeros == -100:
            break
        soma += numeros
        divisores += 1
    print ( f'a soma dos numeros são {soma} divido por {divisores} e {soma / divisores}' )

    # observação; fiz assim pq o usuaruio na fica limitado a apenas 10 numeros


if __name__ == "__main__":
    run()
