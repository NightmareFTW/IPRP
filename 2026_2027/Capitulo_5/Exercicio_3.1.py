import turtle

t = (48, 117, 200, 240, 160, 260, 220)
altura = t
largura = 40

# gráfico de barras, usando o tuplo
def barra(t, altura, largura):
    turtle.penup()
    turtle.goto(-200, 0)
    turtle.pendown()

    # desenha uma barra para cada altura no tuplo
    for h in altura:
        turtle.begin_fill()
        turtle.fillcolor("light blue")
        turtle.left(90)
        turtle.forward(h)
        turtle.right(90)
        turtle.forward(largura)
        turtle.right(90)
        turtle.forward(h)
        turtle.left(90)

        # legenda por cima da barra
        turtle.penup()
        turtle.goto(turtle.xcor() - largura / 2, turtle.ycor() + h)
        turtle.pendown()
        turtle.write(str(h), align="right")
        turtle.penup()
        turtle.goto(turtle.xcor() + largura / 2, turtle.ycor() - h)
        turtle.pendown()
        turtle.end_fill()


    turtle.done()

barra(t, altura, largura)