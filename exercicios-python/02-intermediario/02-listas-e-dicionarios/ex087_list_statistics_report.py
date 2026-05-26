def teste(n):
    soma = sum(n)
    print (soma)
    print ( soma / len(n))
    menor = 99999999
    maior = -9999999
    for i in n:
        if i < menor:
            menor = i
        elif i > maior:
            maior = i
    print (menor , maior)
    for i in range (3):
        dicinario['maior'] = maior
        dicinario['menor'] = menor
        dicinario['media'] = soma / len(n)
        dicinario['soma'] = sum(n)
    return (f'soma:{sum(n)} media:{soma / len(n)}, maior:{maior} e menor:{menor}') 
lista = [ 2 , 3  , 4 , 5]
dicinario = { }


def run():
    # questao 7

    print (teste(lista))
    for chave , valor in dicinario.items():
        print ( f'{chave}:{ valor}')


if __name__ == "__main__":
    run()
