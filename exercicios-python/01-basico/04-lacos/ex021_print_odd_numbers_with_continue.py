def run():
    """Executa este exercicio de forma isolada."""
    global numero
    numero = 0
    while numero < 20:
        numero += 1
        if numero % 2 == 0:
            continue # pular os pares 
        print ('numero impar:', numero)


if __name__ == "__main__":
    run()
