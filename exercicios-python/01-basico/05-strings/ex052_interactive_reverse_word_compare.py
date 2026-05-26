def teste(**n):
    for chave , valor in n.items():
        if chave == valor[::-1]:
            print ('ela é anagrama.')
        else:
            print ('não é anagrama.')


def run():
    global chave, dicinario, valor
    # questao 11




    while True:
        dicinario = {}
        chave = input('digite a primera palavra: ')
        valor = input('digite a segunda palavra para comparar com a promeira: ')
        dicinario[chave] = valor

        (teste(**dicinario))


if __name__ == "__main__":
    run()
