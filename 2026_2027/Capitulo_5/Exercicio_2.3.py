import turtle

def espiral_quadrada():
    incremento = 10
    avanco = incremento

    #turtle.speed(100)
    for n in range(0, 50):
        turtle.forward(avanco)
        turtle.left(90)
        avanco = avanco + incremento
    turtle.done()

espiral_quadrada()