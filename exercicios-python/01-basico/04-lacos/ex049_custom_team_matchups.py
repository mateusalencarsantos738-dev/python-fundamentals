def run():
    """Executa este exercicio de forma isolada."""
    global a, b, c, d, jogos
    a = input('escolha um time:')
    b = input('escolha um time:')
    c = input('escolha um time:')
    d = input('escolha um time:')
    jogos = 0
    for i in (a , b ,c , d):
        for i2 in(a, b , c , d, ):
            if i == i2:
                continue
            print (f'{i} x {i2}')
            jogos += 1
    print (f'jogos: {jogos}')


if __name__ == "__main__":
    run()
