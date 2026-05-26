def run():
    """Executa este exercicio de forma isolada."""
    global centena, dezena, numero, unidade, valor_toral
    # 26
    numero = int(input('coloque um numero:'))
    centena = numero // 100
    dezena = (numero  % 100) // 10
    unidade = (numero % 10)
    valor_toral = ((centena ** 3) + (dezena ** 3) + (unidade ** 3))
    if numero == valor_toral:
        print ('esse numero é Armstrong')
    else:
        print ('nao é Armstrong')


if __name__ == "__main__":
    run()
