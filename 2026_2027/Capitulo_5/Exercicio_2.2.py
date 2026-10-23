import turtle

def desenhar_poligonos():
    i = 3

    turtle.penup()
    turtle.goto(-200, 0)

    for i in range(3, 9):
        for espaco in range(i):
            turtle.forward(50)
            turtle.left(360 / i)
        turtle.penup()
        turtle.forward(80)
        turtle.pendown()

    turtle.done()

desenhar_poligonos()