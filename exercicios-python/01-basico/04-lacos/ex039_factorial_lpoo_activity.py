def run():
    """Executa este exercicio de forma isolada."""
    global num, valor
    # 6 atividade 
    num = int(input('coloque um valor:'))
    valor = 1
    for i in range(num, 0, -1):
        valor *= i 
    print (f'O fatorial é {valor}')


if __name__ == "__main__":
    run()
