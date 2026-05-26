def val_senha(n):
    if len(n) < 8:
        print (f'senha com menos de 8 caracters [{n}] corrija senha e coloque todos os requisistos.')
        return False

    maisculo_senha = False
    minusculo_senha = False
    numero_senha = False

    for i in n:
        if 'A' <= i <= 'Z':
            maisculo_senha = True
        elif  'a' <= i <= 'z':
            minusculo_senha = True
        elif '0' <= i <= '9':
            numero_senha = True
    if maisculo_senha and minusculo_senha and numero_senha:
        print ('Senha validada')
        return True
    else:
        print (f'senha invalida {n} corrija senha e coloque todos os requisistos.')
        return False


def run():
    global teste
    # questao 5

    
    while True:
        print ('A senha deve ter pelo menos uma letra maiuscula e minuscula e um numero e no minimo 8 caractres.' )
        teste = input('Digite um senha: ')
        if val_senha(teste):
            break


if __name__ == "__main__":
    run()
