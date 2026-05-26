def run():
    """Executa este exercicio de forma isolada."""
    global palidromio, verdade
    # 16 atividade
    verdade = True
    while verdade:
        palidromio = input('digite algo para ver se é palidromo:')
        if palidromio == palidromio[::-1]:
            verdade = False
        else:
            print (f'{palidromio} ele não e um palidromo.')
    print (f'{palidromio} ele é uma palidromo')


if __name__ == "__main__":
    run()
