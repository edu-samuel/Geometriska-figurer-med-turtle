import turtle

def rita_kvadrat(t, sida, farg):
    t.pencolor(farg)
    for i in range(4):
        t.forward(sida)
        t.left(90)


def rita_triangel(t, sida, farg):
    t.pencolor(farg)
    for i in range(3):
        t.forward(sida)
        t.left(120)


def rita_cirkel(t, radie, farg):
    t.pencolor(farg)
    t.circle(radie)


def rita_blomma(t, kronblad, sida, farg):
    vinkel = 360 / kronblad

    for i in range(kronblad):
        rita_kvadrat(t, sida, farg)
        t.left(vinkel)

def huvudprogram():
    t = turtle.Turtle()
    t.speed(5)

    while True:
        print("\n--- TURTLE MÖNSTER ---")
        print("1. Rita kvadrat")
        print("2. Rita triangel")
        print("3. Rita cirkel")
        print("4. Rita blomma")
        print("5. Avsluta")

        val = input("Valj: ")

        if val == "1":
            sida = int(input("Sida: "))
            farg = input("Farg: ")
            rita_kvadrat(t, sida, farg)

        elif val == "2":
            sida = int(input("Sida: "))
            farg = input("Farg: ")
            rita_triangel(t, sida, farg)

        elif val == "3":
            radie = int(input("Radie: "))
            farg = input("Farg: ")
            rita_cirkel(t, radie, farg)

        elif val == "4":
            kronblad = int(input("Antal kronblad: "))
            sida = int(input("Sida: "))
            farg = input("Farg: ")
            rita_blomma(t, kronblad, sida, farg)

        elif val == "5":
            turtle.done()
            break

        else:
            print("Ogiltigt val, försok igen.")


if __name__ == "__main__":
    huvudprogram()