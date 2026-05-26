def run():
    """Executa este exercicio de forma isolada."""
    global num, resultado
    # 4 atividade 
    num = int(input('coloque um valor:'))
    resultado = 0 
    for i in range(0, 10 + 1):
        resultado = num * i
        print (f'{num} x {i}={resultado}' )


if __name__ == "__main__":
    run()
