def run():
    """Executa este exercicio de forma isolada."""
    global maior, num1, num2, num3, num4
    num1 = int(input('primeiro numro'))
    num2 = int(input('primeiro numro'))
    num3 = int(input('primeiro numro'))
    num4 = int(input('primeiro numro'))
    maior = num1
    for numero in (num2, num3, num4):
        if numero >= maior:
            maior = numero
    print(f'Maior: {maior}')


if __name__ == "__main__":
    run()
