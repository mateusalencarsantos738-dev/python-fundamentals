def primo (numb):
    """Imprimi números primos"""
    verdade =  ' ele é primo'
    
    for i in range( 2 , numb):
        if numb % i == 0:
            
            verdade =  ('Ele não é  primo')
            break
    print ( verdade)


def run():
    global teste, x


        

    x = int(input(' Digite um número: '))
        
    teste = primo(x)


if __name__ == "__main__":
    run()
