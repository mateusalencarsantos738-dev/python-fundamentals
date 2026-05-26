def run():
    """Executa este exercicio de forma isolada."""
    global investimento, juros, total_acumulado
    investimento = float(input('Digite o valor do investimento mensal: '))
    juros = float(input('Digite o valor dos juros (% ao mês): '))
    total_acumulado = 0

    for i in range(12):
        total_acumulado = total_acumulado + investimento + (total_acumulado * juros / 100)
    
    print('Total do investimento em um ano: R$ {:.2f}'.format(total_acumulado))


if __name__ == "__main__":
    run()
