alunos = {
    'joao': {'idade': 20, 'nota': 8.5},
    'maria': {'idade': 22, 'nota': 9.0},
    'carlos': {'idade': 19, 'nota': 7.8}
}


def run():
    for x , z in alunos.items():
        print ()
        print (f'nome:{x}')
        print (f"Idade: {z['idade']}")
        print (f"Idade: {z['nota']}")
        print ()
        print ( '-----------------------------------------------------------------------------------------------')


if __name__ == "__main__":
    run()
