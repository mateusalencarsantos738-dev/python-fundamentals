def run():
    """Executa este exercicio de forma isolada."""
    global lista, num, teste, valor
    # atividade 3 Escreva um algoritmo que encontre o maior valor de uma lista.
    teste = 0
    num = int(input('Quantos numeros terá para soma:'))
    lista = []
    for i in range (num):
        valor = int(input('insira:'))
        lista.append(valor)
    for i in (lista ):
        if teste < i:
            teste = i  
          
    print (teste)


if __name__ == "__main__":
    run()
