def run():
    """Executa este exercicio de forma isolada."""
    global num
    # 5 atividade 
    num = int(input('coloque um valor:'))
    for i in range(10, num -1, -1):
        print (i)


if __name__ == "__main__":
    run()
