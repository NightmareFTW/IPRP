import turtle
import math

def poligono_regular(raio, n):
    for i in range(n):
        lado = 2 * raio * math.sin(math.pi / n)
        turtle.forward(lado)
        turtle.right(360/n)

poligono_regular(50, 100)