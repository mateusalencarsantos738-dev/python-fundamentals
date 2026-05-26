def run():
    """Executa este exercicio de forma isolada."""
    global a, b, fib, fib_ate
    # O original tem while True sem comando de parada; executa uma rodada.
    fib_ate = int(input('Ate aonde calucular ?'))
    a = 0
    b = 1
    for i in range(fib_ate):
        print(a, b)
        fib = a + b
        a = b
        b = fib


if __name__ == "__main__":
    run()
