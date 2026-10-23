import turtle

def desenhar_bandeira(largura):
    turtle.speed(100)
    altura = 2 * largura / 3
    turtle.penup()
    turtle.goto(-largura/2, altura/2)
    turtle.pendown()

    # desenhar retângulo verde
    turtle.color("black", "green")
    turtle.begin_fill()
    for dummy in range(2):
        turtle.forward(2 * largura / 5)
        turtle.right(90)
        turtle.forward(altura)
        turtle.right(90)
    turtle.end_fill()

    # desenhar retângulo vermelho
    turtle.penup()
    turtle.goto(-largura/2 + 2 * largura / 5, altura/2)
    turtle.pendown()
    turtle.color("black", "red")
    turtle.begin_fill()
    for dummy in range(2):
        turtle.forward(3 * largura / 5)
        turtle.right(90)
        turtle.forward(altura)
        turtle.right(90)
    turtle.end_fill()

    # desenhar círculo amarelo
    turtle.penup()
    # localização do circulo
    turtle.goto(-largura / 2 + 2 * largura / 5, -largura / 2/3)
    turtle.pendown()
    
    turtle.color("black", "yellow")
    turtle.begin_fill()
    turtle.circle(altura / 4)
    turtle.end_fill()
    turtle.hideturtle()

desenhar_bandeira(300)
turtle.done()