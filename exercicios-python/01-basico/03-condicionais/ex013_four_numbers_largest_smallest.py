def run():
    """Executa este exercicio de forma isolada."""
    global a, b, c, d
    # 16
    a = int(input('coloque um numero:'))
    b = int(input('coloque um numero:'))
    c = int(input('coloque um numero:'))
    d = int(input('coloque um numero:'))
    if a > b and a > c and a > d:
        print (f'o maior numero é {a}')
    elif b > a and b > c and b > d:
        print (f'o maior e {b}')
    elif c > a and c > b and c > d:
        print (f'o maior e {c}')
    elif d > a and d > b and d > c:
        print (f'o maior e {d}')
    if a < b and a < c and a < d:
        print (f'o menor numero é {a}')
    elif b < a and b < c and b < d:
        print (f'o menor e {b}')
    elif c < a and c < b and c < d:
        print (f'o menor e {c}')
    elif d < a and d < b and d < c:
        print (f'o menor e {d}')


if __name__ == "__main__":
    run()
