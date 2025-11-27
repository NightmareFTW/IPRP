'''
T.P.C -


Notas:



'''

# TEST CODE:


import turtle

t = turtle.Turtle()
t.speed(0)

LADO = 100

def triangulo(lado, fill):
    """Desenha um triângulo com lado dado.
       A tartaruga parte do vértice central e desenha para fora."""
    if fill:
        t.begin_fill()

    # Desenha um triângulo equilátero: 3 lados com o mesmo comprimento
    for _ in range(3):
        t.forward(lado)
        t.left(120)

    if fill:
        t.end_fill()

# Colocar tartaruga no centro
t.penup()
t.goto(0, 0)
t.pendown()

# 👉 Triângulo preto 1 (por exemplo apontado para cima)
t.setheading(90)      # 90 graus = para cima
triangulo(LADO, True)

# 👉 Triângulo preto 2 (oposto ao anterior)
# TODO: roda 180 graus e desenha outro triangulo preenchido


# 👉 Triângulos brancos
# TODO: escolhe duas outras direcções (ex.: 0 e 180, ou 45 e 225)
# e desenha triângulos com fill=False

turtle.done()