def run():
    """Executa este exercicio de forma isolada."""
    global num
    # O original tem while True sem parada; executa uma tentativa.
    try:
        num = int(input('Digite um número: '))
        print('Você digitou:', num)
    except ValueError:
        print('Erro: você não digitou um número válido.')


if __name__ == "__main__":
    run()
