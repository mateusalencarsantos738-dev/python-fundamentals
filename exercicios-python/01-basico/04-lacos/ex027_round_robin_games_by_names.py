def run():
    """Executa este exercicio de forma isolada."""
    global jogos, times
    times = ["A", "B", "C", "D"]
    jogos = 0

    for i in range(len(times)):
        for j in range(i + 1, len(times)):
            print(f"{times[i]} vs {times[j]}")
            jogos += 1

    print(f"\nTotal de jogos: {jogos}")


if __name__ == "__main__":
    run()
