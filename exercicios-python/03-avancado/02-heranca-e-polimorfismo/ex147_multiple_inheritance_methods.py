class A:
    def falar(self):
        print ( 'Clase A')
class B:
    def gritar(self):
        print ('Clase B')
class C (A , B):
    pass


def run():
    global c

    c = C()
    c.falar()
    c.gritar()


if __name__ == "__main__":
    run()
