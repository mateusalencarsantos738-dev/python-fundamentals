def run():
    """Executa este exercicio de forma isolada."""
    global num, valor
    # 3 atividade 
    num = int(input('coloque um valor:'))
    valor = 0 
    for i in range(0, num + 1):
        valor += i
    print (f'total:{valor}')


if __name__ == "__main__":
    run()
