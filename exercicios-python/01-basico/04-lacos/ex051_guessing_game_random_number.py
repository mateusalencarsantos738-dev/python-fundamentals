from time import sleep
import random


def run():
    """Executa este exercicio de forma isolada."""
    global block, num, num_sort, tentativas
    num_sort = random.randint(1, 9)
    tentativas = 3
    block = 1
    print (num_sort)

    while True:
        num = int(input('Digite um número de 1 a 9: '))

        if num == num_sort:
            print('Você acertou mizeravi kkk')
            break

        elif num > num_sort:
            print(f'O número do sorteio é menor. Tente de novo. O máximo são {tentativas} tentativa(s)')
            tentativas -= 1

        elif num < num_sort:
            print(f'O número do sorteio é maior. Tente de novo. O máximo são {tentativas} tentativa(s)')
            tentativas -= 1

        if tentativas == 0:
            if block == 1:
                while True:
                    tentativas = 3
                    print('Bloqueado')
                    print('Daqui a 10 segundos será desbloqueado')
                    sleep(10)
                    break

    print('Fim')


if __name__ == "__main__":
    run()
