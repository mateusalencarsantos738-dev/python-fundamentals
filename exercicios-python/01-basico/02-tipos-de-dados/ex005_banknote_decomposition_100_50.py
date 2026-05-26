def run():
    """Executa este exercicio de forma isolada."""
    global notaso, notaso50, valor
    # Correcao minima de `notaso = // 100`.
    valor = 2458
    notaso = valor // 100
    valor = valor % 100
    notaso50 = valor // 50
    print(notaso)
    print(notaso50)


if __name__ == "__main__":
    run()
