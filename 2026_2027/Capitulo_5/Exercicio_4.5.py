import turtle
import math


def espirografo(raio_fixo, raio_circunferencia, distancia):

    raio_fixo = input("Indique o valor para R (raio da circunferência fixa): ")
    raio_circunferencia = input("Indique o valor para r (raio da circunferência que rola no interior): ")
    distancia = input("Indique o valor de d (distância do lápis ao centro): ")

    raio_fixo = float(raio_fixo)
    raio_circunferencia = float(raio_circunferencia)
    distancia = float(distancia)

    turtle.penup()
    turtle.goto(raio_fixo - raio_circunferencia + distancia, 0)
    turtle.pendown()
    turtle.speed(0)


    # 360 * (raio_circunferencia / 10)    maybe?? needs testing
    r = 360 * (raio_circunferencia / 10)

    for theta in range(0, int(r)):
        t = theta * math.pi / 180
        x = (raio_fixo - raio_circunferencia) * math.cos(t) + distancia * math.cos(t * (raio_fixo - raio_circunferencia) / raio_circunferencia)
        y = (raio_fixo - raio_circunferencia) * math.sin(t) - distancia * math.sin(t * (raio_fixo - raio_circunferencia) / raio_circunferencia)
        turtle.goto(x, y)

    turtle.hideturtle()
    turtle.done()

espirografo(0, 0, 0)