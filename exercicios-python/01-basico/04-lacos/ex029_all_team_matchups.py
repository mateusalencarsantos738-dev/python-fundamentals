def run():
    """Executa este exercicio de forma isolada."""
    for t1 in ('a', 'b', 'c', 'd'):
        for t2 in ('a', 'b', 'c', 'd'):
            if t1 != t2:
                print(t1, 'vs', t2)


if __name__ == "__main__":
    run()
