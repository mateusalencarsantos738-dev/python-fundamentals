def run():
    """Executa este exercicio de forma isolada."""
    global palavra, t
    #12 questao
    t = ('pare')
    while True:
        palavra = (input('digite uma palavra:'))
        if palavra == t:
            break
        for i in (palavra):
            print (i)


if __name__ == "__main__":
    run()
