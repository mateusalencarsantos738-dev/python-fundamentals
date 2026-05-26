def run():
    """Executa este exercicio de forma isolada."""
    global negativos, num, valor
    #11 questao
    negativos = 0
    valor = 0
    while True:
        num = int(input('digite um numero de negativo: '))
        if num == 0:
            break
        elif num < 0:
            valor += 1
    print (f'Você escerveu {valor} negativo(s)')


if __name__ == "__main__":
    run()
