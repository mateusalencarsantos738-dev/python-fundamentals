def imprimi_todos(**kwargs):
    for chave , valor in kwargs.items():
        print (f'{chave}:{valor}')


def run():
    imprimi_todos(nome= 'Ana', idade = 25 , cidade='sp')


if __name__ == "__main__":
    run()
