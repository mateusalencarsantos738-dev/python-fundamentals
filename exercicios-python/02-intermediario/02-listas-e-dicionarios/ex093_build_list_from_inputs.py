def run():
    """Executa este exercicio de forma isolada."""
    global itens, lista, teste
    # atividade 1
    lista = []
    itens = int(input('quantos itens vão ter a sua lista:'))
    for i in range ( itens ):
        teste = input(f'coloque os {itens}: ')
        lista.append (teste)
    print (f'{lista}')


if __name__ == "__main__":
    run()
