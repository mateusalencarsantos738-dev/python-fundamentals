from time import sleep


def run():
    """Executa este exercicio de forma isolada."""
    global hor, min, seg
    # O original esperaria ate 77 horas; executa 5 segundos por padrao.
    seg = 0
    min = 0
    hor = 0
    for _ in range(5):
        seg += 1
        if seg == 60:
            seg = 0
            min += 1
        if min == 60:
            min = 0
            hor += 1
        sleep(1)
        print(f'{hor} HORAS {min} MINUTOS {seg} SEGUNDOS')
    print(f'{hor} HORAS{min} MINUTOS {seg}SEGUNDOS')


if __name__ == "__main__":
    run()
