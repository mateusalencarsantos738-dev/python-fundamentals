def run():
    """Executa este exercicio de forma isolada."""
    global maior, num1, num2, num3
    num1 = int(input('Digite o primeiro valor:'))
    num2 = int(input('Digite o segundo valor:'))
    num3 = int(input('Digite o terceiro valor:'))
    maior = num1
    for numero in (num2, num3):
        if numero > maior:
            maior = numero
    print(f'Maior: {maior}')


if __name__ == "__main__":
    run()
