def run():
    """Executa este exercicio de forma isolada."""
    global num
    # 2 atividade 
    num = int(input('coloque um valor:'))
    for i in range(0, num + 1):
        if i % 2 == 0:
            print (i)


if __name__ == "__main__":
    run()
