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

    # 👉 TODO: completa aqui o desenho de um triângulo.
    # Pensa: 3 lados, todos com o mesmo comprimento.
    # Podes usar forward(...) e left(...) com um ângulo fixo (ex.: 120 se for equilátero)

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
# Desenha dois triângulos brancos nas direcções 0 e 180
t.penup()
t.goto(0, 0)
t.pendown()
t.setheading(0)       # 0 graus = para a direita
triangulo(LADO, False)

t.penup()
t.goto(0, 0)
t.pendown()
t.setheading(180)     # 180 graus = para a esquerda
triangulo(LADO, False)

turtle.done()