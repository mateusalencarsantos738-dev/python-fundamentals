def run():
    """Executa este exercicio de forma isolada."""
    global salario
    # 12
    salario = int(input('Qual o valor do salario ?')) # 
    if salario >= 1500:
        print (f'seu salario novo é {salario * 1.10: .2f}')
    else:
        print (f'seu salario atual é {salario * 1.05: .2f}')


if __name__ == "__main__":
    run()
