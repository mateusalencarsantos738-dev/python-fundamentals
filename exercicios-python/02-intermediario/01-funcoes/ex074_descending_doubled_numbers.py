numeros = [99, 2, 3, 4]


def run():
    global dobros, dobros_ordenados
    dobros = list(map(lambda x: x * 2, numeros))  # map
    dobros_ordenados = sorted(dobros, reverse = True)  # ordem decrescente
    print(dobros_ordenados)


if __name__ == "__main__":
    run()
