def run():
    """Executa este exercicio de forma isolada."""
    global num_str, soma
    # 17 atividade
    while True:
        num_str = (input("Digite um número ou 'pare' para encerrar: "))
        if num_str == 'pare':
            break
        soma = 0
        for i in num_str:
            print (i)
            soma += int(i)
    
        print (soma)


if __name__ == "__main__":
    run()
