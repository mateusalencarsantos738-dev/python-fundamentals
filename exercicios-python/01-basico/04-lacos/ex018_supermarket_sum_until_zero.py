def run():
    """Executa este exercicio de forma isolada."""
    global numero, soma
    # exemplo de como funciona um caixa de supeer mercado
    soma = 0
    numero = 1
    while numero != 0:
        numero = float(input('digite 0 para sair.'))
        soma += numero 
        print ( 'Soma total:', soma )


if __name__ == "__main__":
    run()
