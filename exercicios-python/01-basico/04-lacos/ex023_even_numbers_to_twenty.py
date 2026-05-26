def run():
    """Executa este exercicio de forma isolada."""
    global i
    i = 2
    while i <= 20:
        if i % 2 == 0:
            print(i)
        i += 1
    # 2


if __name__ == "__main__":
    run()
