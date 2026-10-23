import turtle
import random

def ceu_estrelado():
    n = 50

    # window_width e window_height
    window_width = 800
    window_height = 800
    turtle.setup(window_width, window_height)


    turtle.speed(100)
    turtle.begin_fill()
    turtle.fillcolor("midnight blue")
    turtle.penup()
    turtle.goto(-400, 400)
    turtle.pendown()
    turtle.goto(400, 400)
    turtle.goto(400, -400)
    turtle.goto(-400, -400)
    turtle.goto(-400, 400)
    turtle.end_fill()
    
    for dummy in range(n):
        # Localização aleatória da estrela
        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        turtle.penup()
        turtle.goto(x, y)
        turtle.pendown()

        # Stamp
        turtle.color("white")
        turtle.shapesize(random.randint(1, 2))
        turtle.shape("circle")
        turtle.stamp()

    turtle.done()

ceu_estrelado()