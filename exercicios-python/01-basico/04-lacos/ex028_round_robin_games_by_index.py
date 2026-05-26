def run():
    """Executa este exercicio de forma isolada."""
    global jogos, times
    times = ["A", "B", "C", "D"]
    jogos = 0

    for i in range(4):
        for j in range(i + 1, 4):
            print(f"{times[i]} vs {times[j]}")
            jogos += 1

    print(f"\nTotal de jogos: {jogos}")


if __name__ == "__main__":
    run()
