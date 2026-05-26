def run():
    """Executa este exercicio de forma isolada."""
    global num_str, res, soma
    # 17 atividade
    num_str = (input("Digite um número: "))
    soma = 0
    res = 0
    for i in num_str:
        print (i)
        soma += int(i)
    
    print (soma)


if __name__ == "__main__":
    run()
