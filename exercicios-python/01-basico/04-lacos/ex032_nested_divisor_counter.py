def run():
    """Executa este exercicio de forma isolada."""
    global divisor, num
    num = int(input('Digite um número: '))
    divisor = 0

    for i in range(1, num + 1):
        for j in range(1, i + 1):
            if i % j == 0:
                divisor += 1
        if divisor == 2:
            print('O número {} é primo'.format(i))
        divisor = 0


if __name__ == "__main__":
    run()
