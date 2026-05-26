def run():
    """Executa este exercicio de forma isolada."""
    global lista, num, valor, varialvel, varialvel_1
    # O original consulta ocorrencias em loop infinito; executa uma consulta.
    num = int(input('Quantos números você quer inserir na lista? '))
    lista = []
    for i in range(num):
        valor = input('insira:')
        lista.append(valor)
    varialvel = 0
    varialvel_1 = input('Qual elementos voçê que saber?')
    for i in lista:
        if varialvel_1 == i:
            varialvel += 1
    print(varialvel)


if __name__ == "__main__":
    run()
