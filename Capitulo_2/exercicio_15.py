import turtle

def nautilus_quadrado(tamanho, angulo, incrementos):
    for i in range(incrementos):
        for n in range(4):
            turtle.forward(tamanho + i * 6)
            turtle.left(90)
        turtle.left(angulo)
nautilus_quadrado(20, 15, 30)

turtle.hideturtle()
turtle.done()