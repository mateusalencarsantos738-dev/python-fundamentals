def run():
    """Executa este exercicio de forma isolada."""
    global centena, dezena, numero, soma, unidade
    #26
    numero = int (input('digite um numero de três dígitos:'))
    centena = numero  // 100
    dezena =  (numero % 100) // 10
    unidade = numero  % 10 
    print (dezena)
    soma = (centena ** 3) + ( dezena ** 3) + (unidade ** 3)
    if soma == numero: 
        print ('È um numero de Armtrog')
    else: print ('Não é um ')


if __name__ == "__main__":
    run()
