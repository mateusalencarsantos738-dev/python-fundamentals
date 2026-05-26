def run():
    """Executa este exercicio de forma isolada."""
    global magico, matriz, quinze, soma
    # quetão 17.
    matriz = [
        [6, 1, 8],
        [7, 5, 3],
        [2, 9, 4]
    ]
    magico = True
    quinze = 15
    soma = 0
    for i in range(len(matriz)):
        soma = 0
        for j in range(len(matriz)):
            print (matriz[i][j])
            soma += matriz[i][j]
        if soma != quinze:
            magico = False
            print ('oi')
            
        
    for i in range(len(matriz)):
        soma = 0
        for j in range(len(matriz)):
            print (matriz[j][i])
            soma += matriz[j][i]
        if soma != quinze:
            magico = False
            print ('oi')



    soma = matriz[0][0] + matriz[1][1] + matriz[2][2] 
    if soma != 15:
        magico = False
    
    soma = matriz[0][2] + matriz[1][1] + matriz[2][0]
    if soma != 15:
        magico = False
    if magico:
        print ( ' Ele é magico')
    else:
        print ( ' Ele não é magic')


if __name__ == "__main__":
    run()
