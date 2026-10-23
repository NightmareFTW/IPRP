import turtle

def desenhar_degraus(n):
    n = input("Indique o número de degraus: ")

    for i in range(0, int(n)):
        turtle.forward(50)
        turtle.left(90)
        turtle.forward(50)
        turtle.right(90)

    turtle.done()

desenhar_degraus(0)