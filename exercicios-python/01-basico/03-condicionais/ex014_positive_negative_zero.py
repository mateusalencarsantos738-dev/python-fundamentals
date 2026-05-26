def run():
    """Executa este exercicio de forma isolada."""
    global numero
    #1
    numero = int(input('escreva um numero:'))
    if numero > 0:
        print ('ele é  positio')
    elif numero < 0:
        print ('ele é negativo')
    else:
        print ('ele é zero')


if __name__ == "__main__":
    run()
