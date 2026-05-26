def run():
    """Executa este exercicio de forma isolada."""
    global num, soma
    #14 questao
    num = 0
    soma = 0
    while num <= 100:
        soma = float(input('digite numeros ate passar de 100!!!: '))
        num += soma 
    print (f'Seu numero foi {num}')


if __name__ == "__main__":
    run()
