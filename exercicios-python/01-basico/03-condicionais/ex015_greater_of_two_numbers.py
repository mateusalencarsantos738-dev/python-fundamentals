def run():
    """Executa este exercicio de forma isolada."""
    global a, b
    # 2. Leia dois números e imprima o maior deles.
    a = int(input('coloque um numero:'))
    b = int(input('coloque um numero:'))
    if a > b:
        print (f'esse numero {a}')
    else:
        print (f'esse numero {b}')


if __name__ == "__main__":
    run()
