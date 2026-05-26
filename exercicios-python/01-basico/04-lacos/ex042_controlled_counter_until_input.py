def run():
    """Executa este exercicio de forma isolada."""
    global cont, goku, i
    i = 0
    cont = int(input('coloque ate aonde vc quer que o contador chegue:'))
    goku = True
    while goku:
   
        i += 1
        print (i)
        if i == cont:
            goku = False


if __name__ == "__main__":
    run()
