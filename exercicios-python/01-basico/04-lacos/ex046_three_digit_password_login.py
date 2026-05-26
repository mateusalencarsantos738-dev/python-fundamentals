def run():
    """Executa este exercicio de forma isolada."""
    global senha, tranca
    # atividade senha de 3 digitos
    senha = input('digite umas senha ate 3 caracteres:')
    while len(senha) < 3 or len(senha) > 3:
        senha = input('digite umas senha ate 3 caracteres!!!:')
        if len(senha) == 3:
            break
    print (senha)
    while True:
        tranca =  (input('digite senha para entra:'))
        if tranca == senha:
            print (f'Entrando, senha confirmada.')
            break
        else: 
            print (f'sua senha está errada. corrija: {tranca}')
    print (f'Sua senha é {senha} e você realizou o login')
    print ( f'sua senha somada a 1 da {int(senha) + 1}.'  )


if __name__ == "__main__":
    run()
