import turtle


numero_aneis = 6
largura_anel = 20
lista_cores = ["red", "white"]


def alvo(numero_aneis, largura_anel, lista_cores):
    r = int(numero_aneis * largura_anel)

    for n in range(numero_aneis, 0, -1):
        #turtle.speed(100)
        
        turtle.penup()
        turtle.goto(0, -r)
        turtle.pendown()

        turtle.fillcolor(lista_cores[n % len(lista_cores)])
        turtle.begin_fill()
        turtle.circle(r)
        turtle.end_fill()
        r -= largura_anel

        turtle.hideturtle
    turtle.done()

alvo(numero_aneis, largura_anel, lista_cores)