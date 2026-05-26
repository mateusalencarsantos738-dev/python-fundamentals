def teste(**n):
    for i , m  in n.items():
        for l in m:
            if l == "m" or l == "M":
                
                yield i , m
            else:
                break
dicionario = { 'user1': 'Mateus' , 'user2': 'maria', 'user3': 'jadson', 'user4': 'malu'}


def run():
    # questao 9

    for i , n in teste(**dicionario):
        print (n)


if __name__ == "__main__":
    run()
