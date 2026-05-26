def fatorial (n):
    
    print (n)    
    if n == m:
        return n   
    else: 
        return fatorial(n + 1)


def run():
    global m


    
    m = int(input('Digite ate aonde seu contador vai: '))
    print (fatorial(0))


if __name__ == "__main__":
    run()
