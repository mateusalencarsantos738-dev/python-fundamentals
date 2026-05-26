def run():
    """Executa este exercicio de forma isolada."""
    global nota
    # 13. Leia a nota de um aluno e classifique:
    # • Nota >= 9: Excelente
    # • 7 <= Nota < 9: Bom
    # • 5 <= Nota < 7: Regular
    # • Nota < 5: Insuficiente
    nota = float(input('nota do aluno:'))
    if nota >= 9:
        print (f'uau sua nota {nota} e foda')
    elif nota >= 7:
        print (f'uau sua nota {nota} e boa')
    elif nota >= 5:
        print (f'uau sua nota {nota} e mais ou menos lixo')
    else:
        print (f'burro nota {nota} nao passa!')


if __name__ == "__main__":
    run()
