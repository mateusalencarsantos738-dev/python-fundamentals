def teste(**dicionario):
    for i , n in dicionario.items():
        print( i , n)
biblioteca = {'goku': {'teste' , 2222} , 'gohan': {9999999999} }


def run():
    # questao 4


    teste(**biblioteca)


if __name__ == "__main__":
    run()
